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
  - Stadiums → `sports-facility`; clubs → `sports-organization`; a mosque → `religious-organization`; a university → `school`; 白宫/帝国大厦 → `building`; 中央公园 and squares → `park`.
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

## Edits so far (most recent last)

- applied modify: Both runs again wrote (中 :op1 事件/演唱会) in doc 17
- applied add: Both runs nested identity-91 under 宣布 and 确认 in doc 17 s5 and s35
- applied add: Runs wrote identity-91 for 女王 and company for 法国 电视台
- applied add: Both runs kept these nouns bare
- applied add: Both runs wrote 走散-01, 逮捕/捕-01, 写-01 and 拍-01
- applied add: Both runs wrote one event with and-dates
- applied add: Run 2 put partial-affirmative on 怀疑 itself; gold has its content events neutral-affirmative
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

The practice material is given to you in 11 parts; this is part 1. The current notes already hold what you wrote from the earlier parts.

## Practice document 1 (zh-t0008)

The document, one sentence per line: the sentence number, a tab, its words.

1	3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 1853 年 2 月 21 日 获得 授权 ， 于 1854 至 1889 年 间 生产 的 一种 金币 。
2	硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草 组成 的 花环 。
3	1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 分币 。
4	两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。
5	部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。
6	朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 是 别具一格 。
7	金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。
8	虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷入 动荡 后 ， 3 美元 金币 基本上 在 东部 的 商品 交易 中 难得 一见 ， 并且 此后 再也 没有 出现 过 大范围 流通 。
9	3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。
10	这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1870-S 版 ， 确认 存在 的 仅有 一枚 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1c / 金币
        :quant 3
        :unit (s1u / 美元))
    :ARG2 (s1k / 金币
        :quant 1
        :unit (s1ku / 种)
        :ARG1-of (s1d / 设计-01
            :ARG0 (s1p / individual-person
                :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
                :ARG1-of (s1r / have-org-role-91
                    :ARG2 (s1m / government-organization
                        :name (s1mn / name :op1 "美国" :op2 "铸币局"))
                    :ARG3 (s1e / 雕刻师
                        :mod (s1s / 首席))))
            :aspect performance)
        :ARG0-of (s1h / 获得-01
            :ARG1 (s1a / 授权-01
                :ARG1 s1k
                :aspect performance)
            :temporal (s1t / date-entity :year 1853 :month 2 :day 21)
            :aspect performance)
        :ARG1-of (s1g / 生产-01
            :duration (s1b / between
                :op1 (s1t1 / date-entity :year 1854)
                :op2 (s1t2 / date-entity :year 1889))
            :aspect habitual))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2e / 刻有-01
        :ARG1 (s2f / 正面
            :part-of (s2c / 硬币))
        :ARG2 (s2t / 头像
            :part-of (s2g / 女神
                :mod (s2z / 自由)
                :ARG0-of (s2d / 戴-01
                    :ARG1 (s2h / 头饰
                        :mod (s2gz / 公主
                            :mod (s2y / 原住民
                                :mod (s2m / 美洲)))))))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2j / 中间
            :part-of (s2b / 背面
                :part-of s2c))
        :ARG2 (s2n / and
            :op1 (s2v / 面值)
            :op2 (s2w / 年份))
        :aspect state)
    :op3 (s2o / have-91
        :ARG1 s2c
        :ARG2 (s2q / 花环
            :ARG0-of (s2zu / 组成-01
                :ARG1 (s2x / and
                    :op1 (s2x1 / 玉米)
                    :op2 (s2x2 / 小麦)
                    :op3 (s2x3 / 棉花)
                    :op4 (s2x4 / 烟草))
                :aspect state))
        :place (s2p / 周围)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-02
    :ARG0 (s3g / government-organization
        :name (s3gn / name :op1 "联邦" :op2 "国会"))
    :ARG2 (s3f / 发行-01
        :ARG1 (s3c / 硬币
            :material (s3y / 银)
            :quant 3
            :unit (s3u / 美分))
        :aspect performance)
    :temporal (s3t / date-entity :year 1851)
    :purpose (s3b / 不再-01
        :ARG0 (s3x / 需要-02
            :ARG0 (s3p / 人
                :refer-number plural)
            :ARG2 (s3s / 使用-01
                :ARG0 s3p
                :ARG1 (s3m / 分币
                    :material (s3tt / 铜)
                    :ARG0-of (s3bd / 不得人心-01
                        :mod (s3h / 很)
                        :aspect state))
                :aspect habitual)
            :temporal (s3k / 购买-01
                :ARG0 s3p
                :ARG1 (s3st / 邮票
                    :quant 3
                    :unit (s3u2 / 美分))
                :aspect habitual)
            :temporal (s3j / 今后)
            :aspect state)
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4p / 通过-01
    :ARG0 (s4g / government-organization
        :name (s4gn / name :op1 "国会"))
    :ARG1 (s4f / 法案
        :ARG0-of (s4a / 授权-02
            :ARG2 (s4i / 发行-01
                :ARG1 (s4c / 金币
                    :quant 3
                    :unit (s4u / 美元))
                :aspect performance)
            :aspect performance))
    :mod (s4y / 又)
    :temporal (s4h / 后
        :op1 (s4q / temporal-quantity
            :quant 2
            :unit (s4n / 年)))
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 认为-01
    :ARG0 (s5s / 来源
        :quant (s5b / 部分))
    :ARG1 (s5h / have-purpose-91
        :ARG1 (s5c / 金币
            :mod (s5z / 这种))
        :ARG2 (s5f / 方便-02
            :ARG0 s5c
            :ARG1 (s5g / 购买-01
                :ARG0 (s5p / 人
                    :refer-number plural)
                :ARG1 (s5y / 邮票)
                :mod (s5d / 大量)
                :aspect habitual)
            :aspect state)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6x / 想-04
    :ARG0 (s6p / individual-person
        :name (s6n / name :op1 "朗埃克"))
    :ARG1 (s6b / 办法
        :quant (s6q / 多种)
        :ARG0-of (s6g / 确保-01
            :ARG1 (s6h / have-91
                :ARG1 (s6a / and
                    :op1 (s6c / 币
                        :mod (s6xn / 新))
                    :op2 (s6c2 / 金币
                        :quant 2.5
                        :unit (s6u / 美元)))
                :ARG2 (s6r / 区别
                    :ARG0-of (s6k / 显著-01
                        :aspect state))
                :aspect state)
            :manner (s6o / and
                :op1 (s6t / 薄-01
                    :ARG0 (s6bq / 坯饼
                        :ARG1-of (s6ca / 采用-01
                            :ARG0 s6p
                            :aspect performance))
                    :mod (s6m / 更)
                    :aspect state)
                :op2 (s6j / 别具一格-01
                    :ARG0 (s6tu / 图案
                        :ARG1-of (s6d2 / 设计-01
                            :ARG0 s6p
                            :aspect performance))
                    :mod (s6y / 也)
                    :aspect state))
            :aspect performance))
    :temporal (s6d / 设计-01
        :ARG0 s6p
        :ARG1 (s6cc / 金币)
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7e / 出产-01
        :ARG1 (s7c / 金币
            :quant (s7o / 超过-01
                :ARG1 100000)
            :unit (s7u / 枚))
        :mod (s7j / 就)
        :temporal (s7y / 年
            :ord (s7r / ordinal-entity :value 1)
            :temporal (s7h / 后
                :op1 (s7t / 投产-01
                    :ARG1 s7c
                    :aspect performance)))
        :aspect performance)
    :ARG2 (s7l / 有限-01
        :ARG0 (s7d / 程度
            :mod (s7f / 流通-01
                :ARG0 s7c
                :aspect state))
        :mod (s7m / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8a / and
        :op1 (s8j / 接受-01
            :ARG0 (s8d / 地区
                :quant (s8q / 部分)
                :part-of (s8w / 西岸
                    :part-of (s8c1 / country
                        :name (s8n1 / name :op1 "美国"))))
            :ARG1 (s8z / 纸币)
            :polarity -
            :aspect habitual)
        :op2 (s8s / 使用-01
            :ARG0 s8d
            :ARG1 (s8e / and
                :op1 (s8g / 金币)
                :op2 (s8y / 银币))
            :mod (s8o / 只)
            :aspect habitual))
    :ARG2 (s8k / and
        :op1 (s8i / 不同-01
            :ARG0 (s8f / 情况
                :possessor (s8t / 东部))
            :mod (s8m / 截然)
            :aspect state)
        :op2 (s8x / 难得一见-00
            :ARG1 (s8c / 金币
                :quant 3
                :unit (s8u / 美元))
            :place (s8jy / 交易
                :mod (s8sp / 商品)
                :place (s8t2 / 东部))
            :mod (s8ji / 基本上)
            :mod (s8te / 特别)
            :temporal (s8h / 后
                :op1 (s8r / 陷入-01
                    :ARG0 (s8jj / 经济)
                    :ARG1 (s8dd / 动荡)
                    :cause (s8bf / 爆发-01
                        :ARG1 (s8nz / 内战)
                        :aspect performance)
                    :aspect performance))
            :aspect state)
        :op3 (s8l / 出现-01
            :ARG1 (s8lt / 流通-01
                :ARG0 s8c
                :mod (s8dg / 大范围)
                :aspect state)
            :polarity -
            :mod (s8zz / 再也)
            :temporal (s8h2 / 后
                :op1 (s8ci / 此))
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9k / consecutive
    :op1 (s9t / 停产-01
        :ARG0 (s9c / 金币
            :quant 3
            :unit (s9u / 美元))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9g / government-organization
            :name (s9gn / name :op1 "国会"))
        :ARG1 (s9a / 授权-02
            :ARG2 (s9f / 发行-01
                :ARG1 s9c
                :aspect performance)
            :aspect performance)
        :temporal (s9n / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10a / and
        :op1 (s10h / have-91
            :ARG1 (s10c / 硬币
                :mod (s10z / 这种))
            :ARG2 (s10v / 版本
                :quant (s10q / 多种)
                :mod (s10y / 年份))
            :aspect state)
        :op2 (s10s / 少-01
            :ARG1 (s10l / 量
                :quant-of (s10m / 铸造-01
                    :ARG1 (s10v2 / 版本
                        :quant (s10x / 许多)
                        :mod (s10w / 其中))
                    :aspect performance))
            :mod (s10d / 都)
            :mod (s10hn / 很)
            :aspect state))
    :ARG2 (s10e / and
        :op1 (s10i / identity-91
            :ARG1 (s10p / 品种
                :ARG1-of (s10r / have-degree-91
                    :ARG2 (s10ra / 罕见)
                    :ARG3 (s10zu / 最为)))
            :ARG2 (s10b2 / 版
                :mod (s10n / 1870-S)
                :ARG1-of (s10k / 打造-01
                    :ARG0 (s10g / government-organization
                        :name (s10gn / name :op1 "旧金山" :op2 "铸币局"))
                    :temporal (s10t / date-entity :year 1870)
                    :aspect performance))
            :mod (s10hs / 还是)
            :aspect state)
        :op2 (s10qr / 确认-01
            :ARG1 (s10cz / 存在-01
                :ARG1 (s10cn / 硬币
                    :quant 1
                    :unit (s10un / 枚)
                    :mod (s10jy / 仅有))
                :aspect state)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :overlap s1h)
               (document-creation-time :before s1b)
               (s1b :overlap s1g)
               (s1d :before s1h)
               (s1h :before s1g)
               (document-creation-time :overlap s1i)
               (document-creation-time :before s2e)
               (document-creation-time :overlap s2e)
               (document-creation-time :overlap s2i)
               (document-creation-time :overlap s2o)
               (document-creation-time :before s3t)
               (s3t :overlap s3a)
               (s3a :after s3f)
               (s3a :after s3b)
               (s3b :overlap s3x)
               (s3x :overlap s3s)
               (s3x :overlap s3k)
               (s3x :depends-on s3j)
               (s3a :after s4h)
               (s4h :after s4p)
               (s4p :after s4a)
               (s4a :overlap s4i)
               (document-creation-time :before s5r)
               (s5r :overlap s5h)
               (s5h :overlap s5f)
               (s5f :overlap s5g)
               (document-creation-time :before s6x)
               (s6x :overlap s6d)
               (s6x :overlap s6g)
               (s6g :overlap s6h)
               (s6g :overlap s6t)
               (s6g :overlap s6j)
               (s6g :overlap s6ca)
               (s6j :overlap s6d2)
               (document-creation-time :before s7e)
               (s7e :after s7t)
               (s7y :depends-on s7t)
               (s7e :overlap s7l)
               (s7l :overlap s7f)
               (document-creation-time :before s8b)
               (s8b :overlap s8j)
               (s8b :overlap s8s)
               (s8b :overlap s8i)
               (s8b :overlap s8x)
               (s8x :after s8r)
               (s8r :after s8bf)
               (s8x :overlap s8lt)
               (s8l :after s8h2)
               (s8h2 :depends-on s8x)
               (document-creation-time :before s9d)
               (s9d :overlap s9t)
               (s9t :before s9z)
               (s9n :depends-on s9d)
               (s9n :overlap s9z)
               (s9z :overlap s9a)
               (s9a :overlap s9f)
               (document-creation-time :before s10t)
               (s10t :overlap s10k)
               (document-creation-time :overlap s10h)
               (document-creation-time :overlap s10s)
               (s10s :overlap s10m)
               (document-creation-time :overlap s10i)
               (document-creation-time :overlap s10qr)
               (s10qr :overlap s10cz))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1h)
            (author :full-affirmative s1a)
            (author :full-affirmative s1g)
            (author :full-affirmative s2e)
            (author :full-affirmative s2i)
            (author :full-affirmative s2o)
            (author :full-affirmative s2zu)
            (author :full-affirmative s3a)
            (author :full-affirmative s3f)
            (author :full-affirmative s3b)
            (s3b :unspecified s3x)
            (s3x :unspecified s3s)
            (s3x :unspecified s3k)
            (author :full-affirmative s3bd)
            (author :full-affirmative s4p)
            (author :full-affirmative s4a)
            (author :full-affirmative s4i)
            (author :full-affirmative s5r)
            (author :full-affirmative s5h)
            (author :full-affirmative s5f)
            (s5f :unspecified s5g)
            (author :full-affirmative s6x)
            (author :full-affirmative s6g)
            (author :full-affirmative s6h)
            (author :full-affirmative s6k)
            (author :full-affirmative s6t)
            (author :full-affirmative s6j)
            (author :full-affirmative s6ca)
            (author :full-affirmative s6d)
            (author :full-affirmative s6d2)
            (author :full-affirmative s7e)
            (author :full-affirmative s7t)
            (author :full-affirmative s7l)
            (author :full-affirmative s7f)
            (author :full-negative s8j)
            (author :full-affirmative s8s)
            (author :full-affirmative s8i)
            (author :full-affirmative s8x)
            (author :full-affirmative s8r)
            (author :full-affirmative s8bf)
            (author :full-affirmative s8lt)
            (author :full-negative s8l)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-affirmative s9a)
            (author :full-affirmative s9f)
            (author :full-affirmative s10h)
            (author :full-affirmative s10s)
            (author :full-affirmative s10m)
            (author :full-affirmative s10i)
            (author :full-affirmative s10k)
            (author :full-affirmative s10qr)
            (author :full-affirmative s10cz))
    :coref ((s1k :same-entity s2c)
            (s2c :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s7c)
            (s7c :same-entity s8c)
            (s8c :same-entity s9c)
            (s9c :same-entity s10c)
            (s3g :same-entity s4g)
            (s4g :same-entity s9g)
            (s4a :same-event s9a)
            (s4i :same-event s9f)
            (s1p :same-entity s6p)
            (s3p :same-entity s5p)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1i / identity-91
    :ARG1 (s1c / 金币
        :quant 3
        :unit (s1u / 美元))
    :ARG2 (s1c2 / 金币
        :quant 1
        :unit (s1u2 / 种)
        :ARG1-of (s1d / 设计-01
            :ARG0 (s1p / individual-person
                :name (s1n / name :op1 "詹姆斯" :op2 "·" :op3 "巴顿" :op4 "·" :op5 "朗埃克")
                :ARG1-of (s1r / have-org-role-91
                    :ARG2 (s1o / government-organization
                        :name (s1n2 / name :op1 "美国" :op2 "铸币局"))
                    :ARG3 (s1e / 雕刻师
                        :mod (s1m / 首席))))
            :aspect performance)
        :ARG0-of (s1g / 获得-01
            :ARG1 (s1a / 授权-01
                :aspect performance)
            :temporal (s1dt / date-entity :year 1853 :month 2 :day 21)
            :aspect performance)
        :ARG1-of (s1s / 生产-01
            :temporal (s1h / 间
                :op1 (s1bt / between
                    :op1 (s1d1 / date-entity :year 1854)
                    :op2 (s1d2 / date-entity :year 1889)))
            :aspect performance))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2l / 刻有-01
        :ARG1 (s2f / 正面
            :part-of (s2c / 硬币))
        :ARG2 (s2h / 头像
            :part-of (s2g / work-of-art
                :name (s2n / name :op1 "自由" :op2 "女神")
                :ARG0-of (s2w / 戴-01
                    :ARG1 (s2t / 头饰
                        :mod (s2q / 公主
                            :mod (s2y / 原住民
                                :place (s2k / continent
                                    :name (s2n2 / name :op1 "美洲")))))
                    :place (s2e / 头)
                    :aspect state)))
        :aspect state)
    :op2 (s2i / identity-91
        :ARG1 (s2z / 中间
            :part-of (s2b / 背面
                :part-of s2c))
        :ARG2 (s2a2 / and
            :op1 (s2m / 面值)
            :op2 (s2y2 / 年份))
        :aspect state)
    :op3 (s2h2 / have-91
        :ARG1 s2c
        :ARG2 (s2r / 花环
            :ARG0-of (s2o / 组成-01
                :ARG1 (s2a3 / and
                    :op1 (s2x1 / 玉米)
                    :op2 (s2x2 / 小麦)
                    :op3 (s2x3 / 棉花)
                    :op4 (s2x4 / 烟草))
                :aspect state))
        :place (s2p / 周围)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / 授权-01
    :ARG0 (s3g / government-organization
        :name (s3n / name :op1 "联邦" :op2 "国会"))
    :ARG1 (s3f / 发行-01
        :ARG1 (s3c / 硬币
            :material (s3s / 银)
            :quant 3
            :unit (s3u / 美分))
        :aspect performance)
    :temporal (s3d / date-entity :year 1851)
    :purpose (s3z / 不再-01
        :ARG0 (s3x / 需要-02
            :ARG0 (s3p / 人
                :refer-number plural)
            :ARG2 (s3t / 使用-01
                :ARG0 s3p
                :ARG1 (s3b / 分币
                    :material (s3k / 铜)
                    :ARG0-of (s3v / 不得人心-01
                        :mod (s3e / 很)
                        :aspect state)))
            :aspect state)
        :temporal (s3y / 今后)
        :temporal (s3w / 购买-01
            :ARG0 s3p
            :ARG1 (s3m / 邮票
                :quant 3
                :unit (s3u2 / 美分))
            :aspect performance)
        :aspect state)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4p / 通过-01
    :ARG0 (s4g / government-organization
        :name (s4n / name :op1 "国会"))
    :ARG1 (s4l / 法案
        :ARG0-of (s4a / 授权-01
            :ARG1 (s4f / 发行-01
                :ARG1 (s4c / 金币
                    :quant 3
                    :unit (s4u / 美元))
                :aspect performance)
            :aspect performance))
    :temporal (s4h / 后
        :op1 (s4q / temporal-quantity
            :quant 2
            :unit (s4y / 年)))
    :mod (s4m / 又)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5r / 认为-01
    :ARG0 (s5s / 来源
        :quant (s5q / 部分))
    :ARG1 (s5f / 方便-02
        :ARG0 (s5c / 金币
            :mod (s5m / 这种))
        :ARG1 (s5b / 购买-01
            :ARG0 (s5p / 人
                :refer-number plural)
            :ARG1 (s5y / 邮票)
            :manner (s5d / 大量)
            :aspect performance)
        :aspect state)
    :aspect state)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6t / 想-04
        :ARG0 (s6p / individual-person
            :name (s6n / name :op1 "朗埃克"))
        :ARG1 (s6b / 办法
            :quant (s6q / 多种)
            :purpose (s6g / 确保-01
                :ARG1 (s6h / have-91
                    :ARG1 (s6x / and
                        :op1 (s6c / 金币)
                        :op2 (s6c2 / 金币
                            :quant 2.5
                            :unit (s6u / 美元)))
                    :ARG2 (s6r / 区别
                        :ARG0-of (s6v / 显著-01
                            :aspect state))
                    :aspect state)
                :aspect performance))
        :temporal (s6d / 设计-01
            :ARG0 s6p
            :ARG1 s6c
            :aspect performance)
        :aspect performance)
    :op2 (s6a2 / and
        :op1 (s6o / 薄-01
            :ARG0 (s6k / 坯饼
                :ARG1-of (s6e / 采用-01
                    :aspect performance))
            :mod (s6m / 更)
            :aspect state)
        :op2 (s6j / 别具一格-01
            :ARG0 (s6l / 图案
                :ARG1-of (s6d2 / 设计-01
                    :aspect performance))
            :mod (s6y / 也)
            :aspect state)))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7o / 出产-01
        :ARG1 (s7c2 / 金币
            :quant (s7x / 超过-01
                :ARG1 100000)
            :unit (s7u / 枚))
        :temporal (s7y / 年
            :ord (s7d / ordinal-entity :value 1)
            :temporal (s7h / 后
                :op1 (s7t / 投产-01
                    :ARG1 (s7c / 金币)
                    :aspect performance)))
        :mod (s7m / 就)
        :aspect performance)
    :ARG2 (s7l / 有限-01
        :ARG0 (s7g / 程度
            :topic (s7f / 流通-01
                :ARG0 (s7w / thing
                    :refer-person 3rd
                    :refer-number singular)
                :aspect state))
        :mod (s7v / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b / but-91
    :ARG1 (s8a / and
        :op1 (s8j / 接受-01
            :polarity -
            :ARG0 (s8d / 地区
                :quant (s8q / 部分)
                :part-of (s8w / 西岸
                    :part-of (s8k / country
                        :name (s8n / name :op1 "美国"))))
            :ARG1 (s8z / 纸币)
            :aspect state)
        :op2 (s8s / 使用-01
            :ARG0 s8d
            :ARG1 (s8a2 / and
                :op1 (s8g / 金币)
                :op2 (s8y / 银币))
            :mod (s8o / 只)
            :aspect state))
    :ARG2 (s8c / and
        :op1 (s8p / 不同-01
            :ARG0 (s8e / 情况
                :possessor (s8t / 东部))
            :mod (s8m / 截然)
            :aspect state)
        :op2 (s8r / 难得一见-01
            :ARG0 (s8x / 金币
                :quant 3
                :unit (s8u / 美元))
            :place (s8i / 交易
                :mod (s8h / 商品)
                :part-of s8t)
            :temporal (s8f / 后
                :op1 (s8v / 陷入-01
                    :ARG0 (s8l / 经济)
                    :ARG1 (s8dd / 动荡-01
                        :ARG0 s8l
                        :aspect state)
                    :cause (s8bb / 爆发-01
                        :ARG1 (s8nn / 内战)
                        :aspect performance)
                    :aspect performance))
            :mod (s8jj / 基本上)
            :mod (s8tt / 特别)
            :aspect state)
        :op3 (s8ch / 出现-01
            :polarity -
            :ARG1 (s8ll / 流通-01
                :ARG0 s8x
                :mod (s8da / 大范围)
                :aspect state)
            :temporal (s8ci / 此后)
            :mod (s8zz / 再也)
            :aspect performance)))

# ::snt 9
# sentence level graph:
(s9c0 / consecutive
    :op1 (s9t / 停产-01
        :ARG0 (s9c / 金币
            :quant 3
            :unit (s9u / 美元))
        :temporal (s9d / date-entity :year 1889)
        :aspect performance)
    :op2 (s9z / 中止-01
        :ARG0 (s9g / government-organization
            :name (s9n / name :op1 "国会"))
        :ARG1 (s9a / 授权-01
            :ARG1 (s9f / 发行-01
                :ARG1 s9c
                :aspect performance)
            :aspect performance)
        :temporal (s9y / 次年)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10a / and
        :op1 (s10h / have-91
            :ARG1 (s10c / 硬币
                :mod (s10m / 这种))
            :ARG2 (s10v / 版本
                :quant (s10q / 多种)
                :mod (s10y / 年份))
            :aspect state)
        :op2 (s10s / 少-01
            :ARG1 (s10l / 量
                :quant-of (s10z / 铸造-01
                    :ARG1 (s10v2 / 版本
                        :quant (s10x / 许多)
                        :mod (s10w / 其中))
                    :aspect performance))
            :mod (s10d / 都)
            :mod (s10e / 很)
            :aspect state))
    :ARG2 (s10a2 / and
        :op1 (s10i / identity-91
            :ARG1 (s10p / 品种
                :ARG0-of (s10r / 罕见-01
                    :mod (s10g / 最为)
                    :aspect state))
            :ARG2 (s10k / product
                :name (s10n / name :op1 "1870-S" :op2 "版")
                :ARG1-of (s10t / 打造-01
                    :ARG0 (s10o / government-organization
                        :name (s10n2 / name :op1 "旧金山" :op2 "铸币局"))
                    :temporal (s10dt / date-entity :year 1870)
                    :aspect performance))
            :mod (s10j / 还是)
            :aspect state)
        :op2 (s10u / 确认-01
            :ARG1 (s10ex / 存在-01
                :ARG1 (s10c2 / 硬币
                    :quant 1
                    :unit (s10un / 枚)
                    :mod (s10jj / 仅有))
                :aspect state)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :after s1g)
               (s1g :after s1s)
               (document-creation-time :before s1dt)
               (s1dt :overlap s1g)
               (document-creation-time :before s1h)
               (s1h :overlap s1s)
               (present-reference :overlap s1i)
               (present-reference :overlap s2l)
               (present-reference :overlap s2w)
               (present-reference :overlap s2i)
               (present-reference :overlap s2h2)
               (present-reference :overlap s2o)
               (document-creation-time :before s3a)
               (document-creation-time :before s3d)
               (s3d :overlap s3a)
               (s3a :overlap s3f)
               (s3a :after s3z)
               (s3z :overlap s3x)
               (s3z :overlap s3y)
               (s3x :overlap s3t)
               (s3x :overlap s3w)
               (s3a :after s4p)
               (s3a :after s4h)
               (s4h :overlap s4p)
               (s4p :overlap s4a)
               (s4a :overlap s4f)
               (document-creation-time :overlap s5r)
               (s5r :overlap s5f)
               (s5f :overlap s5b)
               (document-creation-time :before s6t)
               (s6t :overlap s6d)
               (s6t :overlap s6g)
               (s6g :overlap s6h)
               (s6t :overlap s6o)
               (s6t :overlap s6j)
               (s6o :overlap s6e)
               (s6j :overlap s6d2)
               (document-creation-time :before s7t)
               (s7t :after s7o)
               (s7t :after s7h)
               (s7t :after s7y)
               (s7y :overlap s7o)
               (s7o :overlap s7l)
               (s7l :overlap s7f)
               (document-creation-time :before s8j)
               (s8j :overlap s8s)
               (s8j :overlap s8p)
               (s8p :overlap s8r)
               (s8r :before s8v)
               (s8v :before s8bb)
               (document-creation-time :before s8f)
               (s8f :overlap s8r)
               (s8v :after s8ci)
               (s8ci :overlap s8ch)
               (document-creation-time :before s9t)
               (s9t :after s9z)
               (document-creation-time :before s9d)
               (s9d :overlap s9t)
               (s9d :after s9y)
               (s9y :overlap s9z)
               (s9z :overlap s9a)
               (s9a :overlap s9f)
               (present-reference :overlap s10h)
               (present-reference :overlap s10s)
               (present-reference :overlap s10i)
               (present-reference :overlap s10r)
               (present-reference :overlap s10u)
               (present-reference :overlap s10ex)
               (document-creation-time :before s10z)
               (document-creation-time :before s10dt)
               (s10dt :overlap s10t))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1d)
            (author :full-affirmative s1g)
            (author :full-affirmative s1a)
            (author :full-affirmative s1s)
            (author :full-affirmative s2l)
            (author :full-affirmative s2w)
            (author :full-affirmative s2i)
            (author :full-affirmative s2h2)
            (author :full-affirmative s2o)
            (author :full-affirmative s3a)
            (author :full-affirmative s3f)
            (s3f :unspecified s3z)
            (s3z :unspecified s3x)
            (s3x :unspecified s3t)
            (s3x :unspecified s3w)
            (author :full-affirmative s3v)
            (author :full-affirmative s4p)
            (author :full-affirmative s4a)
            (author :full-affirmative s4f)
            (author :full-affirmative s5r)
            (author :full-affirmative s5f)
            (s5f :unspecified s5b)
            (author :full-affirmative s6p)
            (s6p :full-affirmative s6t)
            (s6t :unspecified s6g)
            (s6g :unspecified s6h)
            (s6h :unspecified s6v)
            (author :full-affirmative s6d)
            (author :full-affirmative s6o)
            (author :full-affirmative s6e)
            (author :full-affirmative s6j)
            (author :full-affirmative s6d2)
            (author :full-affirmative s7o)
            (author :full-affirmative s7t)
            (author :full-affirmative s7l)
            (author :full-affirmative s7f)
            (author :full-negative s8j)
            (author :neutral-affirmative s8s)
            (author :full-affirmative s8p)
            (author :full-affirmative s8r)
            (author :full-affirmative s8v)
            (author :full-affirmative s8dd)
            (author :full-affirmative s8bb)
            (author :full-negative s8ch)
            (author :full-negative s8ll)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-affirmative s9a)
            (author :full-affirmative s9f)
            (author :full-affirmative s10h)
            (author :full-affirmative s10s)
            (author :full-affirmative s10z)
            (author :full-affirmative s10i)
            (author :full-affirmative s10r)
            (author :full-affirmative s10t)
            (author :full-affirmative s10u)
            (author :full-affirmative s10ex))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6c)
            (s6c :same-entity s7c)
            (s7c :same-entity s8x)
            (s8x :same-entity s9c)
            (s9c :same-entity s10c)
            (s3g :same-entity s4g)
            (s4g :same-entity s9g)
            (s3p :same-entity s5p)
            (s1p :same-entity s6p)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 设计-01
    :ARG0 (s1x2 / 雕刻师
        :name (s1n / name
            :op1 "詹姆斯"
            :op2 "巴顿"
            :op3 "朗埃克")
        :ARG1-of (s1h / have-rel-role-91
            :ARG2 (s1x7 / 首席
                :possessor (s1g / government-organization
                    :name (s1n3 / name
                        :op1 "铸币局")
                    :possessor (s1c / country
                        :name (s1n2 / name
                            :op1 "美国"))))))
    :ARG1 (s1x4 / 金币
        :name (s1t / three-dollar-piece)
        :mod (s1m / monetary-quantity
            :quant 3
            :unit (s1x3 / 美元))
        :ARG0-of (s1x8 / 获得-01
            :ARG1 (s1x9 / 授权)
            :time (s1d / date-entity
                :year 1853
                :month 2
                :day 21)
            :aspect performance)
        :ARG1-of (s1x6 / 生产-01
            :year2 (s1d2 / date-interval
                :op1 1853
                :op2 1889)
            :aspect performance))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 刻有-01
        :ARG1 (s2c / 硬币)
        :ARG2 (s2x2 / 头像
            :ARG1-of (s2i2 / identity-91
                :ARG2 (s2x3 / 女神
                    :mod (s2x4 / 自由)
                    :ARG0-of (s2x13 / 头戴-01
                        :ARG1 (s2x14 / 头饰
                            :possessor (s2x6 / 公主
                                :ARG1-of (s2h / have-rel-role-91
                                    :ARG2 (s2x8 / 原住民
                                        :place (s2x5 / 美洲)))))))))
        :aspect state
        :place (s2x7 / 正面))
    :op2 (s2i4 / identity-91
        :ARG1 s2c
        :ARG2 (s2a3 / and
            :op1 (s2x12 / 年份)
            :op2 (s2x9 / 面值))
        :place (s2x10 / 背面
            :part (s2x11 / 中间))
        :aspect state)
    :op3 (s2x15 / 有-03
        :ARG1 (s2s2 / s2c)
        :ARG2 (s2w / 花环
            :ARG0-of (s2x17 / 组成-01
                :ARG1 (s2a2 / and
                    :op1 (s2x21 / 玉米)
                    :op2 (s2x20 / 小麦)
                    :op3 (s2x19 / 棉花)
                    :op4 (s2x18 / 烟草))))
        :aspect state
        :place (s2x16 / 周围)))

# ::snt 3
# sentence level graph:
(s3x / 授权-01
    :ARG0 (s3g / government-organization
        :name (s3n / name
            :op1 "联邦"
            :op2 "国会"))
    :ARG1 (s3x2 / 发行-01
        :ARG1 (s3x3 / 硬币
            :unit (s3x4 / 美分)
            :quant 3
            :material (s3x15 / 银质))
        :aspect performance)
    :aspect performance
    :time (s3d / date-entity
        :year 1851)
    :purpose (s3x10 / 需要-01
        :ARG0 (s3x5 / 人们)
        :ARG1 (s3x14 / 使用-01
            :ARG1 (s3x7 / 分币
                :material (s3x12 / 铜质)
                :mod (s3x13 / 不得人心))
            :aspect endeavor
            :temporal (s3x6 / 时
                :op1 (s3x9 / 购买-01
                    :ARG0 s3x5
                    :ARG1 (s3x19 / 邮票
                        :quant 3
                        :unit (s3x20 / 美分))
                    :temporal (s3x16 / 今后)
                    :aspect activity)))))

# ::snt 4
# sentence level graph:
(s4x / 发行-01
    :ARG0 (s4g / government-organization
        :name (s4n / name
            :op1 "国会"))
    :ARG1 (s4x7 / 金币
        :quant 3
        :unit (s4x8 / 美元))
    :temporal (s4x2 / 后
        :op1 (s4x3 / 两年))
    :aspect performance
    :manner (s4x5 / 授权-01
        :ARG0 (s4x6 / 法案)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5x / 认为-01
    :ARG0 (s5x2 / 来源
        :mod (s5x3 / 部分))
    :ARG1 (s5i2 / identity-91
        :ARG1 (s5x4 / 金币
            :mod (s5x5 / 这)
            :unit (s5x11 / 种))
        :purpose (s5x6 / 方便-01
            :ARG0 (s5x7 / 人们)
            :ARG1 (s5x8 / 购买-01
                :ARG1 (s5x9 / 邮票)
                :mod (s5x10 / 大量)
                :aspect process)
            :aspect habitual))
    :aspect state)

# ::snt 6
# sentence level graph:
(s6x / 想-01
    :ARG0 (s6p / person
        :name (s6n / name
            :op1 "朗埃克"))
    :ARG1 (s6x11 / 办法
        :purpose (s6e / 确保-01
            :ARG1 (s6e2 / exist-91
                :ARG1 (s6a2 / and
                    :op1 (s6x8 / 新币)
                    :op2 (s6x9 / 金币
                        :quant 2.5
                        :unit (s6x10 / 美元)))
                :ARG2 (s6x6 / 区别
                    :mod (s6x7 / 显著)))
            :aspect state)
        :quant (s6x3 / 多)
        :unit (s6x4 / 种)
        :ARG1-of (s6i2 / identity-91
            :ARG2 (s6a / and
                :op1 (s6x12 / 薄-01
                    :ARG0 (s6x13 / 坯饼)
                    :aspect state)
                :op2 (s6x14 / 别具一格-01
                    :ARG0 (s6x15 / 图案
                        :part-of (s6x16 / 设计))
                    :aspect state))))
    :aspect performance
    :temporal (s6t / 时
        :op1 (s6d2 / 设计-01
            :ARG0 s6p
            :ARG1 (s6x2 / 金币))))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :op1 (s7x / 出产-01
        :ARG1 (s7x1 / 金币
            :ARG1-of (s7x9 / 超过
                :unit (s7x10 / 枚)
                :quant "10万"
                :aspect performance))
        :aspect performance
        :temporal (s7x3 / 后
            :op1 (s7x4 / 投产-01
                :ARG1 s7x1
                :temporal (s7t2 / temporal-quantity
                    :unit (s7x6 / 年)
                    :ord (s7o / ordinal-entity
                        :value (s7x5 / 1)))
                :aspect performance)))
    :op2 (s7x7 / 有限-01
        :ARG0 (s7x11 / 流通-01
            :part (s7x2 / 程度))
        :degree (s7x8 / 非常)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8b2 / but-91
    :op1 (s8a / and
        :op1 (s8x4 / 接受-01
            :ARG0 (s8x3 / 地区
                :mod (s8x8 / 部分)
                :place (s8x5 / 西岸
                    :part-of (s8c / country
                        :name (s8n / name
                            :op1 "美国"))))
            :ARG1 (s8x10 / 纸币)
            :aspect state)
        :op2 (s8x2 / 使用-01
            :ARG1 (s8a2 / and
                :op1 (s8x11 / 金币)
                :op2 (s8x12 / 银币))
            :mod (s8x6 / 只能)
            :aspect state))
    :op2 (s8j / 不同
        :ARG0 (s8k / 情况
            :place (s8c2 / country-region
                :name (s8n4 / name
                    :op1 "东部")))
        :aspect state
        :example (s8a3 / and
            :op1 (s8x17 / 一见
                :ARG1 (s8x18 / 金币
                    :quant 3
                    :unit (s8x19 / 美元))
                :place (s8c3 / country-region
                    :name (s8n3 / name
                        :op1 "东部")
                    :part-of (s8s / s8c))
                :aspect habitual
                :mod (s8x23 / 难得))
            :op2 (s8x24 / 出现-01
                :ARG1 (s8x15 / 流通
                    :ARG0 s8x18
                    :mod (s8x16 / 大范围))
                :aspect performance
                :mod (s8x14 / 再也))
            :temporal (s8x9 / 后
                :op1 (s8x13 / 陷入-01
                    :ARG0 (s8x21 / 经济)
                    :ARG1 (s8x7 / 动荡)
                    :reason (s8x20 / 爆发-01
                        :ARG0 (s8x22 / 内战))
                    :aspect performance)
                :mod (s8x / 特别)))))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9x / 停产-01
        :ARG0 (s9x2 / 金币
            :quant 3
            :unit (s9x3 / 美元))
        :temporal (s9x4 / date-entity
            :year 1889)
        :aspect performance)
    :op2 (s9x5 / 中止-01
        :ARG0 (s9g / government-organization
            :name (s9n / name
                :op1 "国会"))
        :ARG1 (s9x9 / 授权-01
            :ARG1-of (s9x10 / 发行-01
                :ARG1 s9x2)
            :aspect performance)
        :aspect performance
        :temporal (s9x8 / 次年)))

# ::snt 10
# sentence level graph:
(s10b / but-91
    :op1 (s10a / and
        :op1 (s10h / have-91
            :ARG1 (s10x8 / 硬币
                :unit (s10x9 / 种)
                :mod (s10x10 / 这))
            :ARG2 (s10x2 / 版本
                :mod (s10x3 / 年份
                    :mod (s10x4 / 多种)))
            :aspect state)
        :op2 (s10x5 / 少-01
            :ARG1 (s10x6 / 铸造量
                :possessor (s10x7 / 版本
                    :quant (s10x16 / 许多)
                    :mod (s10x17 / 其中)))
            :aspect state))
    :op2 (s10a2 / and
        :op1 (s10i3 / identity-91
            :ARG1 (s10x11 / 品种
                :mod (s10x12 / 罕见
                    :degree intensifier))
            :ARG2 (s10p / product
                :name (s10n2 / name
                    :op1 "1870-S"
                    :op2 "版")
                :ARG1-of (s10x13 / 打造-01
                    :ARG0 (s10g / government-organization
                        :name (s10n / name
                            :op1 "铸币局")
                        :possessor (s10x14 / 旧金山))
                    :aspect performance)
                :ARG1-of (s10x18 / 存在-01
                    :aspect activity)))
        :op2 (s10h3 / have-quant-91
            :ARG1 s10p
            :ARG2 (s10x15 / 一枚
                :quant 1
                :unit (s10x / 枚))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :after s1x)
        (s1x :after s1x6)
        (document-creation-time :before s2x)
        (document-creation-time :before s2i4)
        (present-reference :overlap s2x)
        (present-reference :overlap s2i4)
        (present-reference :overlap s2x15)
        (s3x :after s3x14)
        (document-creation-time :after s3x)
        (s3x6 :overlap s3x14)
        (s3x :after s3x2)
        (s3x :after s3x9)
        (s3x9 :overlap s3x14)
        (s3d :after s4x3)
        (s4x :after s4x2)
        (s4x :after s4x5)
        (document-creation-time :before s5x)
        (s5x6 :overlap s5x8)
        (s5x :after s5x6)
        (document-creation-time :before s6x)
        (s6x :after s6i2)
        (s6x :after s6e)
        (s6d2 :overlap s6x)
        (s6x12 :overlap s6x14)
        (document-creation-time :before s7x)
        (s7x :after s7x7)
        (s8x4 :contained s8x2)
        (s8x20 :after s8x13)
        (s8x13 :overlap s8x23)
        (s8x13 :after s8x24)
        (document-creation-time :before s8x4)
        (s8x20 :after s8x15)
        (s8x13 :after s8x17)
        (s9x :after s9x5)
        (document-creation-time :before s9x)
        (s9x5 :after s9x9)
        (s9x9 :after s9x10)
        (s10h :contained s10i3)
        (s10h :contained s10x13)
        (s10x13 :overlap s10x18)
        (present-reference :overlap s10x5))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x6)
        (author :full-affirmative s1x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x15)
        (author :full-affirmative s2i4)
        (author :full-affirmative s3x)
        (author :full-negative s3x14)
        (root :modal author)
        (author :full-affirmative s3x2)
        (author :full-affirmative s3x)
        (author :neutral-affirmative s3x9)
        (author :partial-affirmative s3x9)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x)
        (root :partial-affirmative s5x)
        (author :full-affirmative s5x8)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x)
        (root :partial-affirmative s5x8)
        (author :full-affirmative s6x)
        (author :full-affirmative s6e2)
        (root :modal author)
        (author :full-affirmative s6e)
        (author :full-affirmative s6x12)
        (author :full-affirmative s6x14)
        (author :full-affirmative s6x)
        (author :full-affirmative s6x12)
        (root :modal author)
        (author :full-affirmative s7x9)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x4)
        (author :full-affirmative s7x7)
        (author :full-affirmative s7x)
        (author :full-affirmative s8x2)
        (root :modal author)
        (author :full-negative s8x4)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8j)
        (author :partial-negative s8x17)
        (author :full-negative s8x24)
        (author :full-affirmative s8x13)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-negative s9x9)
        (author :full-affirmative s9x5)
        (root :modal author)
        (author :full-affirmative s10a)
        (root :modal author)
        (author :full-affirmative s10h)
        (author :full-affirmative s10x5)
        (author :full-affirmative s10x13)
        (author :full-affirmative s10x18)
        (author :full-affirmative s10h3)
        (author :full-affirmative s10x16))
    :coref ((s1x4 :same-entity s2c)
        (s4x7 :same-entity s5x4)
        (s9x2 :same-entity s10x8)))

### Differences between run 1 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; name :op1 "铸币局"; government-organization :possessor country; country; country :name name; name; 金币 :name three-dollar-piece ... (13 more)
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; 金币 :quant 3; 金币 :unit 美元; identity-91 :ARG2 金币; 金币; 金币 :quant 1; 金币 :unit 种; 种; 设计-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "·"; name :op3 "巴顿" ... (23 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: 刻有-01 :ARG1 硬币; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 头戴-01 :ARG0 女神; 头戴-01; 头戴-01 :ARG1 头饰; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲; 刻有-01 :place 正面; identity-91; identity-91 :ARG1 硬币 ... (10 more)
  you have, the gold does not: 刻有-01 :ARG1 正面; 硬币 :part 正面; 女神 :part 头像; 戴-01 :ARG0 女神; 戴-01; 戴-01 :ARG1 头饰; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :mod 美洲; identity-91 :ARG1 中间; 硬币 :part 背面; and :op1 面值; and :op2 年份; and :op3 have-91 ... (6 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 授权-01; 授权-01 :ARG0 government-organization; 授权-01 :ARG1 发行-01; 硬币 :material 银质; 银质; 授权-01 :aspect performance; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 需要-01; 需要-01 :ARG0 人们; 人们; 需要-01 :ARG1 使用-01; 分币 :material 铜质; 铜质 ... (9 more)
  you have, the gold does not: 授权-02; 授权-02 :ARG0 government-organization; 授权-02 :ARG2 发行-01; 硬币 :material 银; 银; 授权-02 :temporal date-entity; 授权-02 :purpose 不再-01; 不再-01; 不再-01 :ARG0 需要-02; 需要-02; 需要-02 :ARG0 人; 人; 人 :refer-number plural; 需要-02 :ARG2 使用-01 ... (16 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :manner 授权-01; 授权-01; 授权-01 :ARG0 法案; 授权-01 :aspect performance
  you have, the gold does not: 通过-01; 通过-01 :ARG0 government-organization; 通过-01 :ARG1 法案; 授权-02 :ARG0 法案; 授权-02; 授权-02 :ARG2 发行-01; 授权-02 :aspect performance; 通过-01 :mod 又; 又; 通过-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 2; temporal-quantity :unit 年 ... (2 more)
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 来源 :mod 部分; 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; 金币 :mod 这; 这; 金币 :unit 种; 种; identity-91 :purpose 方便-01; 方便-01; 方便-01 :ARG0 人们; 人们; 方便-01 :ARG1 购买-01; 购买-01 :aspect process ... (1 more)
  you have, the gold does not: 来源 :quant 部分; 认为-01 :ARG1 have-purpose-91; have-purpose-91; have-purpose-91 :ARG1 金币; 金币 :mod 这种; 这种; have-purpose-91 :ARG2 方便-02; 方便-02; 方便-02 :ARG0 金币; 方便-02 :ARG1 购买-01; 购买-01 :ARG0 人; 人; 人 :refer-number plural; 购买-01 :aspect habitual ... (2 more)
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; person; person :name name; 想-01 :ARG1 办法; 办法 :purpose 确保-01; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; and :op1 新币; 新币; exist-91 :ARG2 区别; 区别 :mod 显著; 显著 ... (15 more)
  you have, the gold does not: 想-04; 想-04 :ARG0 individual-person; individual-person; individual-person :name name; 想-04 :ARG1 办法; 办法 :quant 多种; 多种; 确保-01 :ARG0 办法; 确保-01 :ARG1 have-91; have-91; have-91 :ARG1 and; and :op1 币; 币; 币 :mod 新 ... (24 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01; 有限-01 :ARG0 流通-01 ... (2 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 金币 :quant 超过-01; 超过-01; 超过-01 :ARG1 100000; 金币 :unit 枚; 出产-01 :mod 就; 就; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :temporal 后; but-91 :ARG2 有限-01; 有限-01 :ARG0 程度; 程度 :mod 流通-01; 流通-01 :ARG0 金币 ... (2 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :mod 部分; 地区 :place 西岸; 接受-01 :aspect state; 使用-01 :mod 只能; 只能; 使用-01 :aspect state; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name ... (25 more)
  you have, the gold does not: but-91 :ARG1 and; 地区 :quant 部分; 西岸 :part 地区; 接受-01 :polarity -; 接受-01 :aspect habitual; 使用-01 :ARG0 地区; 使用-01 :mod 只; 只; 使用-01 :aspect habitual; but-91 :ARG2 and; and :op1 不同-01; 不同-01; 不同-01 :ARG0 情况; 情况 :possessor 东部 ... (32 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: 中止-01 :ARG1 授权-01; 授权-01; 发行-01 :ARG1 授权-01; 授权-01 :aspect performance
  you have, the gold does not: 中止-01 :ARG1 授权-02; 授权-02; 授权-02 :ARG2 发行-01; 发行-01 :aspect performance; 授权-02 :aspect performance
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; 硬币 :unit 种; 种; 硬币 :mod 这; 这; 年份 :mod 多种; 少-01 :ARG1 铸造量; 铸造量; 铸造量 :possessor 版本; but-91 :op2 and; 品种 :mod 罕见; 罕见 :degree intensifier; identity-91 :ARG2 product; product ... (18 more)
  you have, the gold does not: but-91 :ARG1 and; 硬币 :mod 这种; 这种; 版本 :quant 多种; 少-01 :ARG1 量; 量; 铸造-01 :quant 量; 铸造-01; 铸造-01 :ARG1 版本; 铸造-01 :aspect performance; 少-01 :mod 都; 都; 少-01 :mod 很; 很 ... (30 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 刻有-01(s2)); (present-reference :overlap identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (方便-01(s5) :overlap 购买-01(s5)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)) ... (37 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 获得-01(s1)); (document-creation-time :before between(s1)); (between(s1) :overlap 生产-01(s1)); (设计-01(s1) :before 获得-01(s1)); (获得-01(s1) :before 生产-01(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 授权-01(s1)); (document-creation-time :overlap 刻有-01(s2)); (document-creation-time :overlap identity-91(s2)); (document-creation-time :overlap have-91(s2)); (author :full-affirmative have-91(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 授权-02(s3)); (授权-02(s3) :after 发行-01(s3)); (授权-02(s3) :after 不再-01(s3)); (不再-01(s3) :overlap 需要-02(s3)); (需要-02(s3) :overlap 使用-01(s3)); (需要-02(s3) :overlap 购买-01(s3)); (需要-02(s3) :depends-on 今后(s3)); (author :full-affirmative 授权-02(s3)); (author :full-affirmative 不再-01(s3)); (不再-01(s3) :unspecified 需要-02(s3)); (需要-02(s3) :unspecified 使用-01(s3)); (需要-02(s3) :unspecified 购买-01(s3)); (author :full-affirmative 不得人心-01(s3)) ... (75 more)

### Differences between run 2 and the gold

Sentence 1 (3 美元 金币 （ 英语 ： three-dollar piece ） 是 由 美国 铸币局 该 局 首席 雕刻师 詹姆斯 · 巴顿 · 朗埃克 设计 ， 18)
  the gold has, you do not: 设计-01 :ARG0 雕刻师; 雕刻师 :name name; name :op2 "巴顿"; name :op3 "朗埃克"; have-rel-role-91 :ARG1 雕刻师; have-rel-role-91; have-rel-role-91 :ARG2 首席; 首席 :possessor government-organization; name :op1 "铸币局"; government-organization :possessor country; country; country :name name; name; 金币 :name three-dollar-piece ... (12 more)
  you have, the gold does not: identity-91; identity-91 :ARG1 金币; 金币 :quant 3; 金币 :unit 美元; identity-91 :ARG2 金币; 金币; 金币 :quant 1; 金币 :unit 种; 种; 设计-01 :ARG0 individual-person; individual-person; individual-person :name name; name :op2 "·"; name :op3 "巴顿" ... (23 more)
Sentence 2 (硬币 正面 刻有 头戴 美洲 原住民 公主 头饰 的 自由 女神 头像 ， 背面 的 中间 是 面值 和 年份 ， 周围 有 玉米 、 小麦 、 棉花 和 烟草)
  the gold has, you do not: 刻有-01 :ARG1 硬币; identity-91 :ARG1 头像; identity-91 :ARG2 女神; 女神; 女神 :mod 自由; 自由; 头戴-01 :ARG0 女神; 头戴-01; 头戴-01 :ARG1 头饰; 头饰 :possessor 公主; have-rel-role-91 :ARG1 公主; have-rel-role-91; have-rel-role-91 :ARG2 原住民; 原住民 :place 美洲 ... (14 more)
  you have, the gold does not: 刻有-01 :ARG1 正面; 硬币 :part 正面; work-of-art :part 头像; work-of-art; work-of-art :name name; name; name :op1 "自由"; name :op2 "女神"; 戴-01 :ARG0 work-of-art; 戴-01; 戴-01 :ARG1 头饰; 头饰 :mod 公主; 公主 :mod 原住民; 原住民 :place continent ... (18 more)
Sentence 3 (1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 )
  the gold has, you do not: 硬币 :material 银质; 银质; 授权-01 :time date-entity; 授权-01 :purpose 需要-01; 需要-01; 需要-01 :ARG0 人们; 人们; 需要-01 :ARG1 使用-01; 分币 :material 铜质; 铜质; 分币 :mod 不得人心; 不得人心; 使用-01 :aspect endeavor; 使用-01 :temporal 时 ... (5 more)
  you have, the gold does not: 硬币 :material 银; 银; 授权-01 :temporal date-entity; 授权-01 :purpose 不再-01; 不再-01; 不再-01 :ARG0 需要-02; 需要-02; 需要-02 :ARG0 人; 人; 人 :refer-number plural; 需要-02 :ARG2 使用-01; 使用-01 :ARG0 人; 分币 :material 铜; 铜 ... (11 more)
Sentence 4 (两年 后 ， 国会 又 通过 法案 授权 发行 3 美元 金币 。)
  the gold has, you do not: 发行-01 :ARG0 government-organization; 发行-01 :temporal 后; 后 :op1 两年; 两年; 发行-01 :manner 授权-01
  you have, the gold does not: 通过-01; 通过-01 :ARG0 government-organization; 通过-01 :ARG1 法案; 授权-01 :ARG1 发行-01; 通过-01 :temporal 后; 后 :op1 temporal-quantity; temporal-quantity; temporal-quantity :quant 2; temporal-quantity :unit 年; 年; 通过-01 :mod 又; 又; 通过-01 :aspect performance
Sentence 5 (部分 来源 认为 ， 这种 金币 是 为了 方便 人们 大量 购买 邮票 。)
  the gold has, you do not: 来源 :mod 部分; 认为-01 :ARG1 identity-91; identity-91; identity-91 :ARG1 金币; 金币 :mod 这; 这; 金币 :unit 种; 种; identity-91 :purpose 方便-01; 方便-01; 方便-01 :ARG0 人们; 人们; 方便-01 :ARG1 购买-01; 购买-01 :mod 大量 ... (2 more)
  you have, the gold does not: 来源 :quant 部分; 认为-01 :ARG1 方便-02; 方便-02; 方便-02 :ARG0 金币; 金币 :mod 这种; 这种; 方便-02 :ARG1 购买-01; 购买-01 :ARG0 人; 人; 人 :refer-number plural; 购买-01 :manner 大量; 购买-01 :aspect performance; 方便-02 :aspect state
Sentence 6 (朗埃克 在 设计 金币 时 想 了 多种 办法 确保 新币 和 2.5 美元 金币 有 显著 区别 ， 不但 采用 的 坯饼 更 薄 ， 而且 设计 图案 也 )
  the gold has, you do not: 想-01; 想-01 :ARG0 person; person; person :name name; 想-01 :ARG1 办法; 确保-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 and; and :op1 新币; 新币; exist-91 :ARG2 区别; 区别 :mod 显著; 显著; 确保-01 :aspect state ... (14 more)
  you have, the gold does not: and :op1 想-04; 想-04; 想-04 :ARG0 individual-person; individual-person; individual-person :name name; 想-04 :ARG1 办法; 办法 :quant 多种; 多种; 确保-01 :ARG1 have-91; have-91; have-91 :ARG1 and; and :op1 金币; have-91 :ARG2 区别; 显著-01 :ARG0 区别 ... (20 more)
Sentence 7 (金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。)
  the gold has, you do not: but-91 :op1 出产-01; 超过 :ARG1 金币; 超过; 超过 :unit 枚; 超过 :quant "10万"; 超过 :aspect performance; 出产-01 :temporal 后; 投产-01 :temporal temporal-quantity; temporal-quantity; temporal-quantity :unit 年; temporal-quantity :ord ordinal-entity; 1; but-91 :op2 有限-01; 有限-01 :ARG0 流通-01 ... (2 more)
  you have, the gold does not: but-91 :ARG1 出产-01; 金币 :quant 超过-01; 超过-01; 超过-01 :ARG1 100000; 金币 :unit 枚; 出产-01 :temporal 年; 年 :ord ordinal-entity; 年 :temporal 后; 金币; 出产-01 :mod 就; 就; but-91 :ARG2 有限-01; 有限-01 :ARG0 程度; 程度 :topic 流通-01 ... (6 more)
Sentence 8 (虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷)
  the gold has, you do not: but-91 :op1 and; 地区 :mod 部分; 地区 :place 西岸; 使用-01 :mod 只能; 只能; but-91 :op2 不同; 不同; 不同 :ARG0 情况; 情况 :place country-region; country-region; country-region :name name; name; name :op1 "东部"; 不同 :aspect state ... (25 more)
  you have, the gold does not: but-91 :ARG1 and; 接受-01 :polarity -; 地区 :quant 部分; 西岸 :part 地区; 使用-01 :ARG0 地区; 使用-01 :mod 只; 只; but-91 :ARG2 and; and :op1 不同-01; 不同-01; 不同-01 :ARG0 情况; 情况 :possessor 东部; 东部; 东部 :part 交易 ... (31 more)
Sentence 9 (3 美元 金币 于 1889 年 停产 ， 国会 在 次年 中止 其 发行 授权 。)
  the gold has, you do not: 发行-01 :ARG1 授权-01
  you have, the gold does not: 授权-01 :ARG1 发行-01; 发行-01 :aspect performance
Sentence 10 (这种 硬币 存在 多种 年份 版本 ， 其中 许多 版本 的 铸造量 都 很 少 ， 但 最为 罕见 的 品种 还是 旧金山 铸币局 1870 年 打造 的 1)
  the gold has, you do not: but-91 :op1 and; 硬币 :unit 种; 种; 硬币 :mod 这; 这; 年份 :mod 多种; 少-01 :ARG1 铸造量; 铸造量; 铸造量 :possessor 版本; but-91 :op2 and; 品种 :mod 罕见; 罕见; 罕见 :degree intensifier; name :op1 "铸币局" ... (12 more)
  you have, the gold does not: but-91 :ARG1 and; 硬币 :mod 这种; 这种; 版本 :quant 多种; 少-01 :ARG1 量; 量; 铸造-01 :quant 量; 铸造-01; 铸造-01 :ARG1 版本; 铸造-01 :aspect performance; 少-01 :mod 都; 都; 少-01 :mod 很; 很 ... (25 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :after 设计-01(s1)); (设计-01(s1) :after 生产-01(s1)); (author :full-affirmative 设计-01(s1)); (document-creation-time :before 刻有-01(s2)); (document-creation-time :before identity-91(s2)); (present-reference :overlap 有-03(s2)); (author :full-affirmative 刻有-01(s2)); (author :full-affirmative 有-03(s2)); (授权-01(s3) :after 使用-01(s3)); (document-creation-time :after 授权-01(s3)); (时(s3) :overlap 使用-01(s3)); (授权-01(s3) :after 发行-01(s3)); (授权-01(s3) :after 购买-01(s3)); (购买-01(s3) :overlap 使用-01(s3)); (author :full-negative 使用-01(s3)); (author :full-affirmative 授权-01(s3)); (author :neutral-affirmative 购买-01(s3)); (author :partial-affirmative 购买-01(s3)); (date-entity(s3) :after 两年(s4)); (发行-01(s4) :after 后(s4)); (发行-01(s4) :after 授权-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :before 认为-01(s5)); (方便-01(s5) :overlap 购买-01(s5)); (认为-01(s5) :after 方便-01(s5)); (root :partial-affirmative 认为-01(s5)); (author :full-affirmative 购买-01(s5)); (author :full-affirmative 方便-01(s5)) ... (34 more)
  you have, the gold does not: (document-creation-time :before 设计-01(s1)); (设计-01(s1) :after 获得-01(s1)); (获得-01(s1) :after 生产-01(s1)); (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 获得-01(s1)); (document-creation-time :before 间(s1)); (间(s1) :overlap 生产-01(s1)); (present-reference :overlap identity-91(s1)); (author :full-affirmative identity-91(s1)); (author :full-affirmative 授权-01(s1)); (present-reference :overlap 戴-01(s2)); (present-reference :overlap have-91(s2)); (present-reference :overlap 组成-01(s2)); (author :full-affirmative 戴-01(s2)); (author :full-affirmative have-91(s2)); (author :full-affirmative 组成-01(s2)); (document-creation-time :before 授权-01(s3)); (document-creation-time :before date-entity(s3)); (date-entity(s3) :overlap 授权-01(s3)); (授权-01(s3) :overlap 发行-01(s3)); (授权-01(s3) :after 不再-01(s3)); (不再-01(s3) :overlap 需要-02(s3)); (不再-01(s3) :overlap 今后(s3)); (需要-02(s3) :overlap 使用-01(s3)); (需要-02(s3) :overlap 购买-01(s3)); (发行-01(s3) :unspecified 不再-01(s3)); (不再-01(s3) :unspecified 需要-02(s3)); (需要-02(s3) :unspecified 使用-01(s3)) ... (81 more)

## Practice document 2 (zh-t0009)

The document, one sentence per line: the sentence number, a tab, its words.

1	苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。
2	苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。
3	头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展示 用家 的 眼部 。
4	和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。
5	头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。
6	苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。
7	目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest Pro 在 美国 刚 推出 时 售卖 1,500 美元 ， 其后 降价 至 999 美元 ， 而 针对 普及 市场 的 最新 款 产品 Quest 3 则 定价 为 500 美元 。
8	Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 跌 百分之 0.8 。
9	微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。
10	除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 MacBook Air 和 其他 星期一 新 发布 的 Mac 产品 一样 ， 处理器 全部 由 苹果 自主 研发 ， 而非 由 处理器 制造商 英特尔 提供 ， 英特尔 当日 股价 下挫 百分之 4.6 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1t / 推出-01
    :ARG0 (s1c / company
        :name (s1n / name :op1 "苹果"))
    :ARG1 (s1d / 装置
        :mod (s1m / 首款)
        :mod (s1r / 现实
            :ARG1-of (s1e / 增强-01
                :aspect state))
        :possessor s1c
        :ARG1-of (s1i / identity-91
            :ARG2 (s1p / product
                :name (s1n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
            :aspect state)
        :ARG1-of (s1v / have-value-91
            :ARG2 (s1q / monetary-quantity
                :quant 3499
                :unit (s1u / 美元))))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2c / company
        :name (s2n / name :op1 "苹果"))
    :ARG1 (s2p / product
        :name (s2n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2a / 活动)
    :temporal (s2d / date-entity
        :weekday (s2w / 星期一)
        :timezone (s2z / 时间
            :mod (s2x / 西岸
                :part-of (s2u / country
                    :name (s2n3 / name :op1 "美国")))))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3s / 搭载-01
        :ARG0 (s3d / 显示器
            :mod (s3m / 头戴))
        :ARG1 (s3b / and
            :op1 (s3c / 传感器
                :quant 5
                :unit (s3u / 个))
            :op2 (s3j / 镜头
                :quant 12
                :unit (s3u2 / 个)))
        :aspect state)
    :op2 (s3p / 配置-01
        :ARG0 s3d
        :ARG1 (s3r / 荧幕
            :quant 1
            :unit (s3u3 / 面)
            :mod (s3k / 4K))
        :affectee (s3y / 眼睛
            :quant 2
            :unit (s3u4 / 个))
        :mod (s3g / 各)
        :aspect state)
    :op3 (s3h / have-91
        :ARG1 (s3z / 正面
            :part-of (s3t / 头盔))
        :ARG2 (s3r2 / 荧幕
            :quant 1
            :unit (s3u5 / 面)
            :ARG0-of (s3x / 展示-01
                :ARG1 (s3e / 眼部
                    :possessor (s3v / 用家))
                :aspect state))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4x / 相同-01
        :ARG0 (s4b / and
            :op1 (s4h / 头盔)
            :op2 (s4w / 传闻
                :temporal (s4e / 早前)))
        :aspect state)
    :op2 (s4k / 控制-01
        :ARG1 s4h
        :medium (s4c / and
            :op1 (s4y / 眼球)
            :op2 (s4s / 手部)
            :op3 (s4v / 语音))
        :aspect state)
    :op3 (s4l / 连线-01
        :ARG0 s4h
        :mod (s4g / 并且)
        :aspect state)
    :op4 (s4o / 操作-01
        :ARG0 s4h
        :ARG1 (s4m / product
            :name (s4n / name :op1 "Mac" :op2 "电脑")
            :possessor (s4p / company
                :name (s4n2 / name :op1 "苹果")))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5p / 配有-01
        :ARG0 (s5h / 头盔)
        :ARG1 (s5m / product
            :name (s5n / name :op1 "M2" :op2 "处理器")
            :possessor (s5c / company
                :name (s5n2 / name :op1 "苹果")))
        :aspect state)
    :op2 (s5b / 表示-01
        :ARG0 (s5g / 公司)
        :ARG1 (s5j / 减少-01
            :ARG0 (s5r / product
                :name (s5n3 / name :op1 "R1" :op2 "处理器")
                :ARG1-of (s5y / 研发-01
                    :mod (s5z / 专门)
                    :mod (s5x / 新)
                    :aspect performance))
            :ARG1 (s5u / 不适
                :temporal (s5q / 操作-01
                    :ARG0 (s5v / 用家)
                    :aspect process))
            :aspect state)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6z / 指-02
    :ARG0 (s6c / company
        :name (s6n / name :op1 "苹果"))
    :ARG1 (s6l / 上市-01
        :ARG0 (s6d / 显示器
            :mod (s6m / 头戴)
            :ARG1-of (s6v / have-value-91
                :ARG2 (s6q / monetary-quantity
                    :quant 3499
                    :unit (s6u / 美元))))
        :temporal (s6t / 初
            :part-of (s6y / 明年))
        :place (s6k / country
            :name (s6n2 / name :op1 "美国"))
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7z / 主导-01
        :ARG0 (s7m / company
            :name (s7n / name :op1 "Meta")
            :ARG0-of (s7s / 收购-01
                :ARG1 (s7o / company
                    :name (s7n2 / name :op1 "Oculus"))
                :temporal (s7d / date-entity :year 2014)
                :aspect performance))
        :ARG1 (s7k / 市场
            :mod (s7h / 头盔
                :mod (s7b / and
                    :op1 (s7x / 现实
                        :mod (s7w / 虚拟)
                        :mod (s7v / VR))
                    :op2 (s7y / 现实
                        :ARG1-of (s7e / 增强-01
                            :aspect state)
                        :mod (s7r / AR)))))
        :temporal (s7t / 目前)
        :aspect state)
    :op2 (s7c / consecutive
        :op1 (s7f / 售卖-01
            :ARG0 s7m
            :ARG1 (s7p / product
                :name (s7n3 / name :op1 "Quest" :op2 "Pro")
                :ARG1-of (s7i / identity-91
                    :ARG2 (s7h2 / 头盔
                        :mod (s7g / 高端)
                        :mod (s7j / 级)))
                :ARG1-of (s7v2 / have-value-91
                    :ARG2 (s7q / monetary-quantity
                        :quant 1500
                        :unit (s7u / 美元))))
            :temporal (s7l / 推出-01
                :ARG1 s7p
                :place (s7q2 / country
                    :name (s7n4 / name :op1 "美国"))
                :mod (s7g2 / 刚)
                :aspect performance)
            :aspect performance)
        :op2 (s7d2 / 降价-01
            :ARG1 s7p
            :extent (s7q3 / monetary-quantity
                :quant 999
                :unit (s7u2 / 美元))
            :temporal (s7t2 / 其后)
            :aspect performance))
    :op3 (s7e2 / 定价-01
        :ARG0 (s7p2 / product
            :name (s7n5 / name :op1 "Quest" :op2 "3")
            :ARG1-of (s7i2 / identity-91
                :ARG2 (s7r2 / 产品
                    :mod (s7z2 / 最新)
                    :mod (s7k2 / 款)
                    :ARG0-of (s7a2 / 针对-01
                        :ARG1 (s7m2 / 市场
                            :mod (s7p3 / 普及))
                        :aspect state))))
        :ARG1 (s7q4 / monetary-quantity
            :quant 500
            :unit (s7u3 / 美元))
        :mod (s7z3 / 则)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8d / 下跌-02
        :ARG0 (s8g / 股价
            :possessor (s8c / company
                :name (s8n / name :op1 "苹果")))
        :source (s8h / 高位
            :temporal (s8t / 当日)
            :ARG1-of (s8v / have-value-91
                :ARG2 (s8q / monetary-quantity
                    :quant 184
                    :unit (s8u / 美元))))
        :temporal (s8b / 后
            :op1 (s8p / 推出-01
                :ARG1 (s8r / product
                    :name (s8n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect performance))
        :aspect performance)
    :op2 (s8e / 报-01
        :ARG0 s8g
        :ARG1 (s8q2 / monetary-quantity
            :quant 179.58
            :unit (s8u2 / 元))
        :temporal (s8s / 收市
            :temporal (s8x / date-entity
                :weekday (s8w / 星期一)))
        :aspect performance)
    :op3 (s8f / 跌-01
        :ARG0 s8g
        :ARG1 (s8y / percentage-entity :value 0.8)
        :ARG2 (s8z / 前一日)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9t / 投入-01
        :ARG0 (s9j / 巨擎
            :mod (s9k / 科技)
            :example (s9e / and
                :op1 (s9m / company
                    :name (s9n / name :op1 "微软"))
                :op2 (s9g / company
                    :name (s9n2 / name :op1 "Google"))
                :op3 (s9d / 等)))
        :ARG1 (s9z / 竞逐-01
            :ARG1 (s9p / 平台
                :mod (s9c / 对话)
                :topic (s9i / 智能
                    :mod (s9r / 人工))))
        :manner (s9l / 陆续)
        :aspect process)
    :op2 (s9f / 发布-01
        :polarity -
        :ARG0 (s9a2 / company
            :name (s9n3 / name :op1 "苹果"))
        :ARG1 (s9x / 产品
            :mod (s9w / 新)
            :mod (s9v / 相关))
        :place (s9h / 大会
            :mod (s9o / 开发商))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10t / 推出-01
        :ARG0 (s10c / company
            :name (s10n / name :op1 "苹果"))
        :ARG1 (s10v / 版本
            :mod (s10q / distance-quantity
                :quant 15
                :unit (s10u / 吋))
            :possessor (s10m / product
                :name (s10n2 / name :op1 "MacBook" :op2 "Air")
                :ARG1-of (s10i / identity-91
                    :ARG2 (s10e / 电脑
                        :mod (s10x / 轻薄)
                        :mod (s10y / 型)
                        :mod (s10g / 个人)
                        :mod (s10h / 笔记本)))))
        :mod (s10z / 还)
        :ord (s10o / ordinal-entity :value 1)
        :ARG1-of (s10s / subtract-91
            :ARG2 (s10k / 更新-01
                :ARG1 (s10p / 操作系统
                    :mod (s10l / 平台)
                    :mod (s10w / 各个))
                :mod (s10r / 年度)
                :aspect performance))
        :aspect performance)
    :op2 (s10b / 相同-01
        :ARG0 (s10d / and
            :op1 (s10m2 / product
                :name (s10n3 / name :op1 "MacBook" :op2 "Air")
                :mod (s10f / 新版))
            :op2 (s10j / 产品
                :mod (s10a2 / 其他)
                :mod (s10b2 / Mac)
                :mod (s10c2 / 新)
                :ARG1-of (s10d2 / 发布-01
                    :temporal (s10t2 / date-entity
                        :weekday (s10w2 / 星期一))
                    :aspect performance)))
        :aspect state)
    :op3 (s10y2 / 研发-01
        :ARG0 s10c
        :ARG1 (s10r2 / 处理器
            :quant (s10q2 / 全部))
        :manner (s10z2 / 自主)
        :substitute (s10v2 / 提供-01
            :polarity -
            :ARG0 (s10e2 / company
                :name (s10n4 / name :op1 "英特尔"))
            :ARG1 s10r2
            :aspect performance)
        :aspect performance)
    :op4 (s10x2 / 下挫-01
        :ARG0 (s10g2 / 股价
            :possessor s10e2)
        :ARG1 (s10p2 / percentage-entity :value 4.6)
        :temporal (s10d3 / 当日)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :depends-on s2d)
               (document-creation-time :depends-on s7d)
               (document-creation-time :depends-on s6y)
               (document-creation-time :depends-on s8x)
               (document-creation-time :depends-on s10t2)
               (document-creation-time :before s1t)
               (document-creation-time :before s2f)
               (s2d :overlap s2f)
               (s1t :overlap s2f)
               (document-creation-time :overlap s3s)
               (document-creation-time :overlap s3p)
               (document-creation-time :overlap s3h)
               (document-creation-time :overlap s3x)
               (document-creation-time :overlap s4x)
               (document-creation-time :overlap s4k)
               (document-creation-time :overlap s4l)
               (document-creation-time :overlap s4o)
               (document-creation-time :overlap s5p)
               (document-creation-time :before s5b)
               (document-creation-time :overlap s5j)
               (document-creation-time :before s5y)
               (document-creation-time :overlap s5q)
               (document-creation-time :before s6z)
               (document-creation-time :after s6l)
               (s6y :overlap s6l)
               (document-creation-time :overlap s7z)
               (document-creation-time :before s7s)
               (s7d :overlap s7s)
               (document-creation-time :before s7f)
               (s7f :after s7d2)
               (s7f :after s7l)
               (document-creation-time :overlap s7e2)
               (document-creation-time :overlap s7a2)
               (document-creation-time :before s8d)
               (s8d :before s8p)
               (s8d :overlap s8e)
               (s8x :overlap s8e)
               (s8d :overlap s8f)
               (document-creation-time :before s9t)
               (document-creation-time :before s9f)
               (s9t :overlap s9f)
               (document-creation-time :before s10t)
               (document-creation-time :before s10k)
               (document-creation-time :overlap s10b)
               (document-creation-time :before s10d2)
               (s10t2 :overlap s10d2)
               (document-creation-time :before s10y2)
               (document-creation-time :before s10v2)
               (document-creation-time :before s10x2))
    :modal ((root :modal author)
            (author :full-affirmative s1t)
            (author :full-affirmative s2f)
            (author :full-affirmative s3s)
            (author :full-affirmative s3p)
            (author :full-affirmative s3h)
            (author :neutral-affirmative s3x)
            (author :full-affirmative s4x)
            (author :neutral-affirmative s4k)
            (author :neutral-affirmative s4l)
            (author :neutral-affirmative s4o)
            (author :full-affirmative s5p)
            (author :full-affirmative s5b)
            (author :neutral-affirmative s5j)
            (author :full-affirmative s5y)
            (author :full-affirmative s5q)
            (author :full-affirmative s6z)
            (author :full-affirmative s6l)
            (author :full-affirmative s7z)
            (author :full-affirmative s7s)
            (author :full-affirmative s7f)
            (author :full-affirmative s7l)
            (author :full-affirmative s7d2)
            (author :full-affirmative s7e2)
            (author :full-affirmative s7a2)
            (author :full-affirmative s8d)
            (author :full-affirmative s8p)
            (author :full-affirmative s8e)
            (author :full-affirmative s8f)
            (author :full-affirmative s9t)
            (author :full-affirmative s9z)
            (author :full-negative s9f)
            (author :full-affirmative s10t)
            (author :full-affirmative s10k)
            (author :full-affirmative s10b)
            (author :full-affirmative s10d2)
            (author :full-affirmative s10y2)
            (author :full-negative s10v2)
            (author :full-affirmative s10x2))
    :coref ((s1c :same-entity s2c)
            (s2c :same-entity s4p)
            (s4p :same-entity s5c)
            (s5c :same-entity s5g)
            (s5g :same-entity s6c)
            (s6c :same-entity s8c)
            (s8c :same-entity s9a2)
            (s9a2 :same-entity s10c)
            (s1d :same-entity s2p)
            (s2p :same-entity s3d)
            (s3d :same-entity s4h)
            (s4h :same-entity s5h)
            (s5h :same-entity s6d)
            (s6d :same-entity s8r)
            (s7p :same-entity s7p)
            (s7m :same-entity s7m)
            (s10m :same-entity s10m2)
            (s2f :same-event s8p)
            (s1t :same-event s2f)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1t / 推出-01
    :ARG0 (s1c / company
        :name (s1n / name :op1 "苹果"))
    :ARG1 (s1p / product
        :name (s1n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro")
        :ARG1-of (s1i / identity-91
            :ARG2 (s1d / 装置
                :mod (s1m / 首款)
                :mod (s1x / 现实
                    :mod (s1y / 增强))
                :possessor s1c)
            :aspect state)
        :ARG1-of (s1h / have-value-91
            :ARG2 (s1q / monetary-quantity
                :quant 3499
                :unit (s1u / 美元))))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2c / company
        :name (s2n / name :op1 "苹果"))
    :ARG1 (s2p / product
        :name (s2n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
    :place (s2a / 活动
        :temporal (s2d / date-entity
            :weekday (s2w / 星期一)
            :timezone (s2z / 时间
                :mod (s2x / 西岸
                    :part-of (s2g / country
                        :name (s2n3 / name :op1 "美国"))))))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / 搭载-01
        :ARG0 (s3d / 显示器
            :mod (s3m / 头戴))
        :ARG1 (s3c / and
            :op1 (s3s / 传感器
                :quant 5
                :unit (s3u / 个))
            :op2 (s3j / 镜头
                :quant 12
                :unit (s3u2 / 个)))
        :aspect state)
    :op2 (s3e / 配置-01
        :ARG0 s3d
        :ARG1 (s3r / 荧幕
            :quant 1
            :unit (s3u3 / 面)
            :mod (s3k / 4K))
        :ARG2 (s3y / 眼睛
            :quant 2
            :unit (s3u4 / 个)
            :mod (s3g / 各))
        :mod (s3p / 并)
        :aspect state)
    :op3 (s3x / exist-91
        :ARG1 (s3f / 正面
            :part-of (s3h / 头盔))
        :ARG2 (s3r2 / 荧幕
            :quant 1
            :unit (s3u5 / 面)
            :ARG0-of (s3z / 展示-01
                :ARG1 (s3v / 眼部
                    :part-of (s3w / 用家))
                :aspect process))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4c / 控制-01
        :ARG1 (s4h / 头盔)
        :medium (s4m / and
            :op1 (s4e / 眼球)
            :op2 (s4s / 手部)
            :op3 (s4v / 语音))
        :manner (s4x / 相同-01
            :ARG0 s4h
            :ARG1 (s4t / 传闻-00
                :temporal (s4z / 早前)
                :aspect state)
            :aspect state)
        :aspect state)
    :op2 (s4l / 连线-01
        :ARG0 s4h
        :aspect state)
    :op3 (s4o / 操作-01
        :ARG0 s4h
        :ARG1 (s4p / product
            :name (s4n / name :op1 "Mac" :op2 "电脑")
            :possessor (s4q / company
                :name (s4n2 / name :op1 "苹果")))
        :aspect state))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 配有-01
        :ARG0 (s5h / 头盔)
        :ARG1 (s5p / product
            :name (s5n / name :op1 "M2" :op2 "处理器")
            :possessor (s5c / company
                :name (s5n2 / name :op1 "苹果")))
        :aspect state)
    :op2 (s5d / 表示-01
        :ARG0 s5c
        :ARG1 (s5j / 减少-01
            :ARG0 (s5r / product
                :name (s5n3 / name :op1 "R1" :op2 "处理器")
                :ARG1-of (s5y / 研发-01
                    :mod (s5z / 专门)
                    :mod (s5x / 新)
                    :aspect performance))
            :ARG1 (s5u / 不适
                :temporal (s5k / 操作-01
                    :ARG0 (s5w / 用家)
                    :aspect process))
            :aspect process)
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6z / 指-02
    :ARG0 (s6c / company
        :name (s6n / name :op1 "苹果"))
    :ARG1 (s6a / and
        :op1 (s6u / 上市-01
            :ARG0 (s6d / 显示器
                :mod (s6m / 头戴))
            :temporal (s6t / 初
                :part-of (s6y / 明年))
            :place (s6g / country
                :name (s6n2 / name :op1 "美国"))
            :aspect performance)
        :op2 (s6i / identity-91
            :ARG1 (s6p / 价格)
            :ARG2 (s6q / monetary-quantity
                :quant 3499
                :unit (s6x / 美元))
            :aspect state))
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7b / 主导-01
        :ARG0 (s7m / company
            :name (s7n / name :op1 "Meta")
            :ARG0-of (s7r / 收购-01
                :ARG1 (s7o / company
                    :name (s7n2 / name :op1 "Oculus"))
                :temporal (s7d / date-entity :year 2014)
                :aspect performance))
        :ARG1 (s7k / 市场
            :mod (s7h / 头盔
                :mod (s7e / and
                    :op1 (s7v / 现实
                        :mod (s7w / 虚拟))
                    :op2 (s7x / 现实
                        :mod (s7y / 增强)))))
        :temporal (s7t / 目前)
        :aspect state)
    :op2 (s7c / consecutive
        :op1 (s7s / 售卖-01
            :ARG1 (s7q / product
                :name (s7n3 / name :op1 "Quest" :op2 "Pro")
                :possessor s7m
                :ARG1-of (s7i / identity-91
                    :ARG2 (s7j / 头盔
                        :mod (s7g / 高端)
                        :mod (s7l / 级))
                    :aspect state)
                :ARG1-of (s7vh / have-value-91
                    :ARG2 (s7mq / monetary-quantity
                        :quant 1500
                        :unit (s7u / 美元))))
            :place (s7p / country
                :name (s7n4 / name :op1 "美国"))
            :temporal (s7f / 推出-01
                :ARG1 s7q
                :mod (s7ga / 刚)
                :aspect performance)
            :aspect performance)
        :op2 (s7dj / 降价-01
            :ARG1 s7q
            :extent (s7z / 至
                :op1 (s7mq2 / monetary-quantity
                    :quant 999
                    :unit (s7u2 / 美元)))
            :temporal (s7qi / 其后)
            :aspect performance))
    :op3 (s7fj / 定价-01
        :ARG0 (s7q3 / product
            :name (s7n5 / name :op1 "Quest" :op2 "3")
            :ARG1-of (s7i2 / identity-91
                :ARG2 (s7cp / 产品
                    :mod (s7zx / 最新款)
                    :ARG0-of (s7zd / 针对-01
                        :ARG1 (s7sc / 市场
                            :mod (s7pj / 普及))))
                :aspect state))
        :ARG1 (s7mq3 / monetary-quantity
            :quant 500
            :unit (s7u3 / 美元))
        :mod (s7ze / 则)
        :aspect state))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8d / 下跌-02
        :ARG0 (s8g / 股价
            :possessor (s8c / company
                :name (s8n / name :op1 "苹果")))
        :source (s8h / 高位
            :ARG1-of (s8i / identity-91
                :ARG2 (s8q / monetary-quantity
                    :quant 184
                    :unit (s8u / 美元))
                :aspect state)
            :temporal (s8t / 当日))
        :temporal (s8b / 后
            :op1 (s8e / 推出-01
                :ARG1 (s8p / product
                    :name (s8n2 / name :op1 "Apple" :op2 "Vision" :op3 "Pro"))
                :aspect performance))
        :aspect process)
    :op2 (s8r / 报-01
        :ARG1 (s8q2 / monetary-quantity
            :quant 179.58
            :unit (s8u2 / 元))
        :temporal (s8s / 收市-00
            :temporal (s8w / date-entity
                :weekday (s8x / 星期一))
            :aspect performance)
        :aspect performance)
    :op3 (s8f / 跌-01
        :ARG0 s8g
        :ARG1 (s8y / percentage-entity :value 0.8)
        :ARG2 (s8z / 前一日)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / 投入-01
        :ARG0 (s9c / 巨擎
            :mod (s9k / 科技)
            :example (s9e / and
                :op1 (s9m / company
                    :name (s9n / name :op1 "微软"))
                :op2 (s9g / company
                    :name (s9n2 / name :op1 "Google"))
                :op3 (s9x / 等)))
        :ARG1 (s9j / 竞逐-01
            :ARG1 (s9p / 平台
                :mod (s9d / 对话)
                :mod (s9r / 人工智能))
            :aspect process)
        :manner (s9l / 陆续)
        :aspect process)
    :op2 (s9f / 发布-01
        :polarity -
        :ARG0 (s9s / company
            :name (s9n3 / name :op1 "苹果"))
        :ARG1 (s9t / 产品
            :mod (s9u / 相关)
            :mod (s9v / 新))
        :place (s9w / 大会
            :mod (s9y / 开发商))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 推出-01
        :ARG0 (s10c / company
            :name (s10n / name :op1 "苹果"))
        :ARG1 (s10v / 版本
            :quant 15
            :unit (s10u / 吋)
            :part-of (s10m / product
                :name (s10n2 / name :op1 "MacBook" :op2 "Air")
                :ARG1-of (s10i / identity-91
                    :ARG2 (s10l / 电脑
                        :mod (s10k / 笔记本)
                        :mod (s10g / 个人)
                        :mod (s10q / 轻薄型))
                    :aspect state)))
        :ARG1-of (s10s / subtract-91
            :ARG2 (s10y / 更新-01
                :ARG1 (s10o / 操作系统
                    :mod (s10p / 各个)
                    :mod (s10r / 平台))
                :mod (s10z / 年度)
                :aspect habitual))
        :mod (s10e / 还)
        :ord (s10d / ordinal-entity :value 1 :unit (s10t / 次))
        :aspect performance)
    :op2 (s10f / 研发-01
        :ARG0 s10c
        :ARG1 (s10h / 处理器
            :possessor (s10x / and
                :op1 (s10w / product
                    :name (s10n3 / name :op1 "MacBook" :op2 "Air")
                    :mod (s10aa / 新版))
                :op2 (s10ab / 产品
                    :mod (s10ac / 其他)
                    :mod (s10ad / product
                        :name (s10n4 / name :op1 "Mac"))
                    :ARG1-of (s10ae / 发布-01
                        :mod (s10af / 新)
                        :temporal (s10ag / date-entity
                            :weekday (s10ah / 星期一))
                        :aspect performance)))
            :mod (s10ai / 全部))
        :mod (s10aj / 自主)
        :substitute (s10ak / 提供-01
            :polarity -
            :ARG0 (s10al / company
                :name (s10n5 / name :op1 "英特尔")
                :ARG1-of (s10am / identity-91
                    :ARG2 (s10an / 制造商
                        :ARG0-of (s10ao / 制造-01
                            :ARG1 s10h))
                    :aspect state))
            :ARG1 s10h
            :aspect performance)
        :aspect performance)
    :op3 (s10ap / 下挫-01
        :ARG0 (s10aq / 股价
            :possessor s10al)
        :ARG1 (s10ar / percentage-entity :value 4.6)
        :temporal (s10as / 当日)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1t)
               (s1t :overlap s2f)
               (document-creation-time :before s2d)
               (s2d :overlap s2f)
               (document-creation-time :overlap s3b)
               (document-creation-time :overlap s3e)
               (document-creation-time :overlap s3x)
               (document-creation-time :overlap s3z)
               (document-creation-time :overlap s4c)
               (document-creation-time :overlap s4l)
               (document-creation-time :overlap s4o)
               (document-creation-time :overlap s5b)
               (document-creation-time :before s5d)
               (document-creation-time :overlap s5j)
               (document-creation-time :before s6z)
               (document-creation-time :after s6u)
               (document-creation-time :overlap s6i)
               (document-creation-time :overlap s7b)
               (document-creation-time :before s7d)
               (s7d :overlap s7r)
               (document-creation-time :before s7s)
               (s7s :before s7f)
               (s7s :after s7dj)
               (document-creation-time :overlap s7fj)
               (document-creation-time :before s8d)
               (s8d :before s8e)
               (s8d :overlap s8r)
               (s8d :overlap s8f)
               (document-creation-time :before s9b)
               (document-creation-time :before s9f)
               (s9b :overlap s9f)
               (document-creation-time :before s10b)
               (document-creation-time :before s10f)
               (document-creation-time :before s10ap)
               (s10b :overlap s10f)
               (s10b :overlap s10ap))
    :modal ((root :modal author)
            (author :full-affirmative s1t)
            (author :full-affirmative s2f)
            (author :full-affirmative s3b)
            (author :full-affirmative s3e)
            (author :full-affirmative s3x)
            (author :neutral-affirmative s3z)
            (author :full-affirmative s4c)
            (author :full-affirmative s4x)
            (author :neutral-affirmative s4l)
            (author :neutral-affirmative s4o)
            (author :full-affirmative s5b)
            (author :full-affirmative s5d)
            (author :neutral-affirmative s5j)
            (author :full-affirmative s6z)
            (author :full-affirmative s6u)
            (author :full-affirmative s6i)
            (author :full-affirmative s7b)
            (author :full-affirmative s7r)
            (author :full-affirmative s7s)
            (author :full-affirmative s7f)
            (author :full-affirmative s7dj)
            (author :full-affirmative s7fj)
            (author :full-affirmative s8d)
            (author :full-affirmative s8e)
            (author :full-affirmative s8r)
            (author :full-affirmative s8f)
            (author :full-affirmative s9b)
            (author :full-affirmative s9j)
            (author :full-negative s9f)
            (author :full-affirmative s10b)
            (author :full-affirmative s10y)
            (author :full-affirmative s10f)
            (author :full-negative s10ak)
            (author :full-affirmative s10ap))
    :coref ((s1t :same-event s2f)
            (s1c :same-entity s2c)
            (s2c :same-entity s4q)
            (s4q :same-entity s5c)
            (s5c :same-entity s6c)
            (s6c :same-entity s8c)
            (s8c :same-entity s9s)
            (s9s :same-entity s10c)
            (s1p :same-entity s2p)
            (s2p :same-entity s3d)
            (s3d :same-entity s4h)
            (s4h :same-entity s5h)
            (s5h :same-entity s6d)
            (s6d :same-entity s8p)
            (s7m :same-entity s7m)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 推出-01
    :ARG0 (s1c / company
        :name (s1n / name
            :op1 "苹果"))
    :ARG1 (s1x3 / 装置
        :mod (s1x4 / 增强
            :mod (s1x5 / 现实))
        :mod (s1x6 / 首款)
        :ARG1-of (s1i3 / identity-91
            :ARG2 (s1p2 / product
                :name (s1n2 / name
                    :op1 "Apple"
                    :op2 "Vision"
                    :op3 "Pro")))
        :ARG1-of (s1h / have-value-91
            :ARG2 (s1m / monetary-quantity
                :quant 3499
                :unit (s1x7 / 美元))))
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2x / 发布-01
    :ARG0 (s2x2 / company
        :name (s2n / name
            :op1 "苹果"))
    :ARG1 (s2x3 / product
        :name (s2n2 / name
            :op1 "Apple"
            :op2 "Vision"
            :op3 "Pro"))
    :place (s2x4 / 活动
        :temporal (s2d / date-entity
            :weekday (s2w / 星期一))
        :timezone (s2x5 / 西岸
            :part-of (s2x6 / 美国)))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3x / 搭载-01
        :ARG1 (s3x2 / 显示器
            :mod (s3x3 / 头戴))
        :ARG2 (s3a2 / and
            :op1 (s3x4 / 传感器
                :quant 5
                :unit (s3x5 / 个))
            :op2 (s3x6 / 镜头
                :quant 12
                :unit (s3x7 / 个)))
        :aspect state)
    :op2 (s3x8 / 配置-01
        :ARG1 (s3x9 / 荧幕
            :quant 1
            :unit (s3x10 / 面)
            :mod (s3x11 / 4K)
            :affectee (s3x13 / 眼睛
                :quant 2
                :unit (s3x14 / 个)))
        :aspect state
        :mod (s3x12 / 各))
    :op3 (s3h / have-91
        :ARG1 (s3x23 / 头盔
            :place (s3x24 / 正面))
        :ARG2 (s3x15 / 荧幕
            :quant 1
            :unit (s3x17 / 面)
            :place-of (s3x16 / 展示-01
                :ARG1 (s3x18 / 眼部
                    :possessor-of (s3x19 / 用家))))
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a3 / and
    :op1 (s4x3 / 相同-01
        :ARG1 (s4x / 传闻
            :mod (s4x14 / 早前))
        :aspect state)
    :op2 (s4x15 / 控制-01
        :ARG1 (s4x17 / 头盔)
        :manner-of (s4x6 / 透过
            :ARG1 (s4a / and
                :op1 (s4x9 / 眼球)
                :op2 (s4x8 / 手部)
                :op3 (s4x5 / 语音)))
        :aspect state)
    :op3 (s4a4 / and
        :op1 (s4x16 / 连线-01
            :ARG1 (s4p / product
                :name (s4n3 / name
                    :op1 "Mac"
                    :op2 "电脑")
                :possessor (s4c / company
                    :name (s4n / name
                        :op1 "苹果")))
            :aspect state)
        :op2 (s4x18 / 操作-01
            :ARG1 s4p
            :instrument (s4s / s4x17)
            :aspect state)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5x19 / 配有-01
        :ARG1 (s5x15 / 头盔)
        :ARG2 (s5p / product
            :name (s5n2 / name
                :op1 "M2"
                :op2 "处理器")
            :possessor-of (s5c / company
                :name (s5n / name
                    :op1 "苹果")))
        :aspect state)
    :op2 (s5x3 / 表示-01
        :ARG0 (s5x4 / 公司)
        :ARG1 (s5x / 减少-01
            :ARG0 (s5p2 / product
                :name (s5n3 / name
                    :op1 "R1"
                    :op2 "处理器")
                :ARG1-of (s5x10 / 研发
                    :ARG0 s5x4
                    :mod (s5x11 / 专门)
                    :mod (s5x9 / 新)
                    :aspect performance))
            :ARG1 (s5x2 / 不适
                :temporal (s5x5 / 时
                    :op1 (s5x12 / 操作-01
                        :ARG0 (s5x8 / 用家))))
            :aspect state)
        :aspect state))

# ::snt 6
# sentence level graph:
(s6x6 / 指-02
    :ARG0 (s6c3 / company
        :name (s6n2 / name
            :op1 "苹果"))
    :ARG1 (s6x7 / 上市-01
        :ARG0 (s6x2 / 显示器
            :ARG1-of (s6h / have-value-91
                :ARG2 (s6m / monetary-quantity
                    :unit (s6x4 / 美元)
                    :quant 3499))
            :mod (s6x5 / 头戴))
        :place (s6c / country
            :name (s6n / name
                :op1 "美国"))
        :aspect performance
        :temporal (s6x / 初
            :op1 (s6x3 / 明年)))
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7d / 主导-01
        :ARG0 (s7c / company
            :name (s7n / name
                :op1 "Meta")
            :ARG0-of (s7x / 收购-01
                :ARG1 (s7c3 / company
                    :name (s7n6 / name
                        :op1 "Oculus"))
                :time (s7t / time
                    :year 2014)
                :aspect performance))
        :ARG1 (s7m / 市场
            :mod (s7h / 头盔
                :mod (s7a4 / and
                    :op1 (s7x8 / 现实
                        :mod (s7x9 / 虚拟)
                        :ARG1-of (s7i2 / identity-91
                            :ARG2 (s7p / product
                                :name (s7n7 / name
                                    :op1 "VR"))))
                    :op2 (s7x10 / 现实
                        :mod (s7x11 / 增强)
                        :ARG1-of (s7i3 / identity-91
                            :ARG2 (s7p2 / product
                                :name (s7n8 / name
                                    :op1 "AR")))))))
        :aspect performance
        :temporal (s7x12 / 目前))
    :op2 (s7s / 售卖-01
        :ARG0 s7c
        :ARG1 (s7h2 / 头盔
            :mod (s7n2 / name
                :op1 "Quest"
                :op2 "Pro")
            :mod (s7g / 高端)
            :mod (s7l / 级))
        :place (s7c2 / country
            :name (s7n3 / name
                :op1 "美国"))
        :value (s7m2 / money-quantity
            :quant 1500
            :unit "美元")
        :aspect performance
        :temporal (s7x13 / 时
            :op1 (s7x2 / 推出-01
                :ARG1 s7h2
                :mod (s7x3 / 刚))))
    :op3 (s7r / 降价-01
        :ARG1 s7h2
        :value (s7m3 / money-quantity
            :quant 999
            :unit "美元")
        :aspect performance
        :temporal (s7x4 / 后
            :op1 "其"))
    :op4 (s7p3 / 定价-01
        :ARG1 (s7h3 / 头盔
            :mod (s7n4 / name
                :op1 "Quest"
                :op2 3)
            :mod (s7n5 / 最新款)
            :mod (s7p4 / 产品)
            :ARG0-of (s7x5 / 针对-01
                :ARG1 (s7x7 / 市场
                    :mod (s7x6 / 普及))
                :aspect state))
        :value (s7m4 / money-quantity
            :quant 500
            :unit "美元")
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8x / 下跌-01
    :ARG1 (s8x3 / 股价
        :possessor-of (s8c / company
            :name (s8n2 / name
                :op1 "苹果"))
        :mod (s8x4 / 高位
            :quant 184
            :unit (s8u / 美元)
            :temporal (s8d / 当日))
        :ARG0-of (s8x9 / 跌-01
            :ARG1 (s8p2 / percentage-entity
                :value 0.8)
            :temporal (s8x10 / 较前一日)
            :aspect performance))
    :ARG2 (s8x5 / 报-01
        :ARG1 s8x3
        :ARG2 (s8m / money-quantity
            :quant 179.58
            :unit (s8u2 / 元))
        :temporal (s8x8 / 收市
            :weekday (s8x7 / 星期一))
        :aspect state)
    :temporal (s8x2 / 后
        :op1 (s8x11 / 推出-01
            :ARG1 (s8p / product
                :name (s8n / name
                    :op1 "Apple"
                    :op2 "Vision"
                    :op3 "Pro")))
        :aspect performance)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9c / contrast-91
    :ARG1 (s9x / 投入-01
        :ARG0 (s9x19 / 巨擎
            :example (s9a2 / and
                :op1 (s9c4 / company
                    :name (s9n / name
                        :op1 "微软"))
                :op2 (s9c2 / company
                    :name (s9n2 / name
                        :op1 "Google")))
            :mod (s9x7 / 科技))
        :ARG1 (s9x2 / 竞逐-01
            :ARG1 (s9x3 / 平台
                :mod (s9x4 / 对话)
                :mod (s9x5 / 智能
                    :mod (s9x6 / 人工))))
        :mod (s9x9 / 陆续)
        :aspect performance)
    :ARG2 (s9x10 / 发布-01
        :ARG0 (s9c3 / company
            :name (s9n3 / name
                :op1 "苹果"))
        :ARG1 (s9x11 / 产品
            :mod (s9x12 / 新)
            :mod (s9x13 / 相关))
        :place (s9x14 / 大会
            :mod (s9x15 / 开发商))
        :temporal (s9x17 / 就)
        :polarity -
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x / 推出-01
        :ARG0 (s10x2 / company
            :name (s10n / name
                :op1 "苹果"))
        :ARG1 (s10x3 / 电脑
            :name (s10n2 / name
                :op1 "MacBook"
                :op2 "Air")
            :mod (s10x4 / 笔记本
                :mod (s10x5 / 个人)
                :mod (s10x6 / 轻薄型))
            :possessor-of (s10x7 / 版本
                :unit (s10x8 / 吋)
                :quant 15))
        :ordinal-entity (s10x9 / 首次)
        :condition (s10x10 / 除开-01
            :ARG1 (s10x11 / 更新-01
                :ARG1 (s10x12 / 系统
                    :mod (s10x13 / 操作
                        :mod (s10x14 / 平台
                            :mod (s10x15 / 各个))))
                :aspect habitual
                :mod (s10x16 / 年度)))
        :aspect performance)
    :op2 (s10x17 / 研发-01
        :ARG0 s10x2
        :ARG1 (s10x18 / 处理器
            :mod (s10x19 / 全部)
            :ARG1-of (s10x37 / 一样-02
                :ARG1 (s10x20 / 产品
                    :mod (s10m / mac)
                    :mod (s10x24 / 其他)
                    :aspect performance
                    :ARG1-of (s10x22 / 发布-01
                        :weekday (s10x23 / 星期一)
                        :mod (s10x21 / 新)
                        :aspect performance))
                :aspect state)
            :possessor (s10p / product
                :name (s10n5 / name
                    :op1 "MacBook"
                    :op2 "Air")))
        :mod (s10x28 / 自主)
        :aspect habitual)
    :op3 (s10b / but-91
        :ARG2 (s10x25 / 提供-01
            :ARG0 (s10x26 / 制造商
                :name (s10n3 / name
                    :op1 "英特尔")
                :mod (s10x27 / 处理器))
            :ARG1 s10x18
            :aspect state))
    :op4 (s10x33 / 下挫-01
        :ARG0 (s10x34 / 股价
            :possessor (s10c / company
                :name (s10n4 / name
                    :op1 "英特尔")))
        :ARG1 (s10p2 / percentage-entity
            :value 4.6)
        :day (s10x36 / 当日)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1x :before s1x7)
        (document-creation-time :before s2x)
        (s3x :overlap s3x8)
        (s3x :overlap s3h)
        (present-reference :overlap s3x16)
        (present-reference :contained s3x)
        (s4x15 :overlap s4x16)
        (s4x16 :overlap s4x18)
        (document-creation-time :before s4x3)
        (s5x19 :after s5x3)
        (document-creation-time :before s5x10)
        (s5x10 :before s5x2)
        (present-reference :overlap s5x)
        (document-creation-time :before s6x6)
        (s6x6 :after s6x7)
        (s7d :before s7s)
        (s7s :after s7r)
        (s7s :after s7p3)
        (s7x12 :after s7x13)
        (s7c :contained s7x12)
        (document-creation-time :before s7x)
        (s7x2 :after s7r)
        (document-creation-time :before s7x5)
        (s8x :before s8x9)
        (s8x :after s8x5)
        (s8x2 :after s8x)
        (document-creation-time :before s8x11)
        (s8x :after s8x11)
        (s9x :overlap s9x10)
        (document-creation-time :before s9x)
        (s10x :overlap s10x22)
        (s10x :after s10x17)
        (s10x :overlap s10x33)
        (document-creation-time :before s10x)
        (s10x11 :after s10x)
        (s10x17 :after s10x33))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x7)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x8)
        (author :full-affirmative s3h)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x3)
        (author :full-affirmative s4x15)
        (author :neutral-affirmative s4x16)
        (author :neutral-affirmative s4x18)
        (author :full-affirmative s4x15)
        (root :modal author)
        (author :full-affirmative s5x19)
        (author :full-affirmative s5x10)
        (author :partial-affirmative s5x)
        (author :full-affirmative s5x3)
        (author :full-affirmative s5x19)
        (root :modal author)
        (author :full-affirmative s6x7)
        (author :full-affirmative s6x6)
        (author :full-affirmative s6x6)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7d)
        (author :full-affirmative s7s)
        (author :full-affirmative s7r)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7p3)
        (author :full-affirmative s7d)
        (root :modal author)
        (author :full-affirmative s8x9)
        (author :full-affirmative s8x5)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x)
        (author :full-negative s9x10)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-negative s9x10)
        (author :full-affirmative s9x)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x33)
        (author :full-negative s10x25)
        (root :modal author)
        (author :full-affirmative s10x)
        (author :full-affirmative s10x22)
        (author :full-affirmative s10x37)
        (author :full-affirmative s10x17)
        (author :full-affirmative s10x17))
    :coref ((s1p2 :same-entity s4x17)))

### Differences between run 1 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 装置 :mod 增强; 增强; 增强 :mod 现实
  you have, the gold does not: 装置 :mod 现实; 增强-01 :ARG1 现实; 增强-01; 增强-01 :aspect state; 装置 :possessor company; identity-91 :aspect state
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 活动 :temporal date-entity; 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: 发布-01 :temporal date-entity; date-entity :timezone 时间; 时间; 时间 :mod 西岸; country :part 西岸; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 荧幕 :affectee 眼睛; have-91 :ARG1 头盔; 头盔 :place 正面; 展示-01 :place 荧幕; 用家 :possessor 眼部
  you have, the gold does not: 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :ARG0 显示器; 配置-01 :affectee 眼睛; have-91 :ARG1 正面; 头盔 :part 正面; 展示-01 :ARG0 荧幕; 眼部 :possessor 用家; 展示-01 :aspect state
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: 相同-01 :ARG1 传闻; 传闻 :mod 早前; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; and :op3 and; and :op1 连线-01; 连线-01 :ARG1 product; and :op2 操作-01; 操作-01 :instrument s4x17; s4x17
  you have, the gold does not: 相同-01 :ARG0 and; and :op1 头盔; and :op2 传闻; 传闻 :temporal 早前; 控制-01 :medium and; and :op3 连线-01; 连线-01 :ARG0 头盔; 连线-01 :mod 并且; 并且; and :op4 操作-01; 操作-01 :ARG0 头盔
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; company :possessor product; 研发 :ARG1 product; 研发; 研发 :ARG0 公司; 研发 :mod 专门; 研发 :mod 新; 研发 :aspect performance; 不适 :temporal 时; 时; 时 :op1 操作-01; 表示-01 :aspect state
  you have, the gold does not: 配有-01 :ARG0 头盔; 配有-01 :ARG1 product; product :possessor company; 研发-01 :ARG1 product; 研发-01; 研发-01 :mod 专门; 研发-01 :mod 新; 研发-01 :aspect performance; 不适 :temporal 操作-01; 操作-01 :aspect process; 表示-01 :aspect performance
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: 初 :op1 明年; 指-02 :aspect state
  you have, the gold does not: 明年 :part 初; 指-02 :aspect performance
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; identity-91 :ARG1 现实; identity-91 :ARG2 product; name :op1 "VR"; 现实 :mod 增强; 增强; identity-91 :ARG1 现实; identity-91 :ARG2 product; name :op1 "AR"; 主导-01 :aspect performance; and :op2 售卖-01; 售卖-01 :ARG1 头盔 ... (35 more)
  you have, the gold does not: 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; 现实 :mod VR; VR; 增强-01 :ARG1 现实; 增强-01; 增强-01 :aspect state; 现实 :mod AR; AR; 主导-01 :aspect state; and :op2 consecutive; consecutive; consecutive :op1 售卖-01 ... (41 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01; 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元 ... (5 more)
  you have, the gold does not: and; and :op1 下跌-02; 下跌-02; 下跌-02 :ARG0 股价; 股价 :possessor company; 下跌-02 :source 高位; have-value-91 :ARG1 高位; have-value-91; have-value-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; 下跌-02 :temporal 后; 推出-01 :aspect performance ... (14 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 平台 :mod 智能; 投入-01 :mod 陆续; 投入-01 :aspect performance; contrast-91 :ARG2 发布-01; 发布-01 :temporal 就; 就
  you have, the gold does not: and :op1 投入-01; and; and :op3 等; 等; 平台 :topic 智能; 投入-01 :manner 陆续; 投入-01 :aspect process; and :op2 发布-01
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: 推出-01 :ARG1 电脑; 电脑 :name name; 笔记本 :mod 个人; 笔记本 :mod 轻薄型; 轻薄型; 版本 :possessor 电脑; 版本 :unit 吋; 版本 :quant 15; 推出-01 :ordinal-entity 首次; 首次; 推出-01 :condition 除开-01; 除开-01; 除开-01 :ARG1 更新-01; 更新-01 :ARG1 系统 ... (32 more)
  you have, the gold does not: 推出-01 :ARG1 版本; 版本 :mod distance-quantity; distance-quantity; distance-quantity :quant 15; distance-quantity :unit 吋; 版本 :possessor product; identity-91 :ARG1 product; identity-91; identity-91 :ARG2 电脑; 电脑 :mod 轻薄; 轻薄; 电脑 :mod 型; 型; 电脑 :mod 个人 ... (39 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (author :full-affirmative 发布-01(s2)); (搭载-01(s3) :overlap 配置-01(s3)); (搭载-01(s3) :overlap have-91(s3)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative 搭载-01(s3)); (控制-01(s4) :overlap 连线-01(s4)); (连线-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (指-02(s6) :after 上市-01(s6)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)); (售卖-01(s7) :after 定价-01(s7)); (目前(s7) :after 时(s7)); (company(s7) :contained 目前(s7)) ... (21 more)
  you have, the gold does not: (document-creation-time :depends-on date-entity(s2)); (date-entity(s2) :overlap 发布-01(s2)); (推出-01(s1) :overlap 发布-01(s2)); (company(s1) :same-entity company(s2)); (装置(s1) :same-entity product(s2)); (推出-01(s1) :same-event 发布-01(s2)); (document-creation-time :overlap 搭载-01(s3)); (document-creation-time :overlap 配置-01(s3)); (document-creation-time :overlap have-91(s3)); (document-creation-time :overlap 展示-01(s3)); (author :neutral-affirmative 展示-01(s3)); (product(s2) :same-entity 显示器(s3)); (document-creation-time :overlap 相同-01(s4)); (document-creation-time :overlap 控制-01(s4)); (document-creation-time :overlap 连线-01(s4)); (document-creation-time :overlap 操作-01(s4)); (author :neutral-affirmative 控制-01(s4)); (company(s2) :same-entity company(s4)); (显示器(s3) :same-entity 头盔(s4)); (document-creation-time :overlap 配有-01(s5)); (document-creation-time :before 表示-01(s5)); (document-creation-time :overlap 减少-01(s5)); (document-creation-time :before 研发-01(s5)); (document-creation-time :overlap 操作-01(s5)); (author :neutral-affirmative 减少-01(s5)); (author :full-affirmative 研发-01(s5)); (author :full-affirmative 操作-01(s5)); (company(s4) :same-entity company(s5)) ... (43 more)

### Differences between run 2 and the gold

Sentence 1 (苹果 推出 公司 首款 增强 现实 装置 “ Apple Vision Pro ” ， 定价 3,499 美元 。)
  the gold has, you do not: 推出-01 :ARG1 装置; 装置 :mod 增强; 增强 :mod 现实; identity-91 :ARG1 装置; identity-91 :ARG2 product; have-value-91 :ARG1 装置
  you have, the gold does not: 推出-01 :ARG1 product; identity-91 :ARG1 product; identity-91 :ARG2 装置; 装置 :mod 现实; 现实 :mod 增强; 装置 :possessor company; identity-91 :aspect state; have-value-91 :ARG1 product
Sentence 2 (苹果 在 美国 西岸 时间 星期一 的 活动 上 发布 Apple Vision Pro 。)
  the gold has, you do not: 活动 :timezone 西岸; 美国 :part 西岸; 美国
  you have, the gold does not: date-entity :timezone 时间; 时间; 时间 :mod 西岸; country :part 西岸; country; country :name name; name; name :op1 "美国"
Sentence 3 (头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展)
  the gold has, you do not: 搭载-01 :ARG1 显示器; 搭载-01 :ARG2 and; 荧幕 :affectee 眼睛; 配置-01 :mod 各; and :op3 have-91; have-91; have-91 :ARG1 头盔; 头盔 :place 正面; have-91 :ARG2 荧幕; 展示-01 :place 荧幕; 用家 :possessor 眼部; have-91 :aspect state
  you have, the gold does not: 搭载-01 :ARG0 显示器; 搭载-01 :ARG1 and; 配置-01 :ARG0 显示器; 配置-01 :ARG2 眼睛; 眼睛 :mod 各; 配置-01 :mod 并; 并; and :op3 exist-91; exist-91; exist-91 :ARG1 正面; 头盔 :part 正面; exist-91 :ARG2 荧幕; 展示-01 :ARG0 荧幕; 用家 :part 眼部 ... (2 more)
Sentence 4 (和 早前 的 传闻 相同 ， 头盔 可 透过 眼球 、 手部 和 语音 控制 ， 并且 能够 连线 并 操作 苹果 的 Mac 电脑 。)
  the gold has, you do not: and :op1 相同-01; 相同-01 :ARG1 传闻; 传闻; 传闻 :mod 早前; and :op2 控制-01; 透过 :manner 控制-01; 透过; 透过 :ARG1 and; and :op3 and; and; and :op1 连线-01; 连线-01 :ARG1 product; and :op2 操作-01; 操作-01 :instrument s4x17 ... (1 more)
  you have, the gold does not: and :op1 控制-01; 控制-01 :medium and; 控制-01 :manner 相同-01; 相同-01 :ARG0 头盔; 相同-01 :ARG1 传闻-00; 传闻-00; 传闻-00 :temporal 早前; 传闻-00 :aspect state; and :op2 连线-01; 连线-01 :ARG0 头盔; and :op3 操作-01; 操作-01 :ARG0 头盔
Sentence 5 (头盔 配有 苹果 的 M2 处理器 ， 公司 表示 为 专门 新 研发 的 R1 处理器 可 减少 用家 操作 时 的 不适 。)
  the gold has, you do not: 配有-01 :ARG1 头盔; 配有-01 :ARG2 product; company :possessor product; 表示-01 :ARG0 公司; 公司; 研发 :ARG1 product; 研发; 研发 :ARG0 公司; 研发 :mod 专门; 研发 :mod 新; 研发 :aspect performance; 不适 :temporal 时; 时; 时 :op1 操作-01 ... (2 more)
  you have, the gold does not: 配有-01 :ARG0 头盔; 配有-01 :ARG1 product; product :possessor company; 表示-01 :ARG0 company; 研发-01 :ARG1 product; 研发-01; 研发-01 :mod 专门; 研发-01 :mod 新; 研发-01 :aspect performance; 不适 :temporal 操作-01; 操作-01 :aspect process; 减少-01 :aspect process; 表示-01 :aspect performance
Sentence 6 (苹果 指 头戴 显示器 会 在 明年 初 于 美国 上市 ， 价格 为 3,499 美元 。)
  the gold has, you do not: 指-02 :ARG1 上市-01; have-value-91 :ARG1 显示器; have-value-91; have-value-91 :ARG2 monetary-quantity; 初 :op1 明年
  you have, the gold does not: 指-02 :ARG1 and; and; and :op1 上市-01; 明年 :part 初; and :op2 identity-91; identity-91; identity-91 :ARG1 价格; 价格; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state
Sentence 7 (目前 虚拟 现实 VR 和 增强 现实 AR 头盔 市场 由 2014 年 收购 Oculus 的 Meta 主导 ， Meta 的 高端 级 头盔 Quest)
  the gold has, you do not: 收购-01 :time time; time; time :year 2014; identity-91 :ARG1 现实; identity-91 :ARG2 product; name :op1 "VR"; identity-91 :ARG1 现实; identity-91 :ARG2 product; name :op1 "AR"; 主导-01 :aspect performance; and :op2 售卖-01; 售卖-01 :ARG0 company; 售卖-01 :ARG1 头盔; 头盔 :mod name ... (33 more)
  you have, the gold does not: 收购-01 :temporal date-entity; date-entity; date-entity :year 2014; 主导-01 :aspect state; and :op2 consecutive; consecutive; consecutive :op1 售卖-01; 售卖-01 :ARG1 product; product :possessor company; identity-91 :ARG1 product; identity-91 :ARG2 头盔; identity-91 :aspect state; have-value-91 :ARG1 product; have-value-91 ... (35 more)
Sentence 8 (Apple Vision Pro 推出 后 ， 苹果 的 股价 由 当日 184 美元 的 高位 下跌 ， 星期一 收市 报 179.58 元 ， 较 前一日 )
  the gold has, you do not: 下跌-01; 下跌-01 :ARG1 股价; company :possessor 股价; 股价 :mod 高位; 高位 :quant 184; 高位 :unit 美元; 跌-01 :temporal 较前一日; 较前一日; 下跌-01 :ARG2 报-01; 报-01 :ARG1 股价; 报-01 :ARG2 money-quantity; money-quantity; money-quantity :quant 179.58; money-quantity :unit 元 ... (7 more)
  you have, the gold does not: and; and :op1 下跌-02; 下跌-02; 下跌-02 :ARG0 股价; 股价 :possessor company; 下跌-02 :source 高位; identity-91 :ARG1 高位; identity-91; identity-91 :ARG2 monetary-quantity; monetary-quantity; monetary-quantity :quant 184; monetary-quantity :unit 美元; identity-91 :aspect state; 下跌-02 :temporal 后 ... (17 more)
Sentence 9 (微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。)
  the gold has, you do not: contrast-91; contrast-91 :ARG1 投入-01; 平台 :mod 智能; 智能; 智能 :mod 人工; 人工; 投入-01 :mod 陆续; 投入-01 :aspect performance; contrast-91 :ARG2 发布-01; 发布-01 :temporal 就; 就
  you have, the gold does not: and :op1 投入-01; and; and :op3 等; 等; 平台 :mod 人工智能; 人工智能; 竞逐-01 :aspect process; 投入-01 :manner 陆续; 投入-01 :aspect process; and :op2 发布-01
Sentence 10 (除开 各个 平台 操作系统 的 年度 更新 外 ， 苹果 还 首次 推出 轻薄 型 个人 笔记本 电脑 MacBook Air 的 15 吋 版本 。 新版 M)
  the gold has, you do not: 推出-01 :ARG1 电脑; 电脑 :name name; 笔记本 :mod 个人; 笔记本 :mod 轻薄型; 版本 :possessor 电脑; 推出-01 :ordinal-entity 首次; 首次; 推出-01 :condition 除开-01; 除开-01; 除开-01 :ARG1 更新-01; 更新-01 :ARG1 系统; 系统; 系统 :mod 操作; 操作 ... (23 more)
  you have, the gold does not: 推出-01 :ARG1 版本; product :part 版本; identity-91 :ARG1 product; identity-91; identity-91 :ARG2 电脑; 电脑 :mod 个人; 电脑 :mod 轻薄型; identity-91 :aspect state; subtract-91 :ARG1 推出-01; subtract-91; subtract-91 :ARG2 更新-01; 更新-01 :ARG1 操作系统; 操作系统; 操作系统 :mod 各个 ... (37 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (推出-01(s1) :before 美元(s1)); (author :full-affirmative 推出-01(s1)); (author :full-affirmative 美元(s1)); (document-creation-time :before 发布-01(s2)); (author :full-affirmative 发布-01(s2)); (搭载-01(s3) :overlap 配置-01(s3)); (搭载-01(s3) :overlap have-91(s3)); (present-reference :overlap 展示-01(s3)); (present-reference :contained 搭载-01(s3)); (author :full-affirmative have-91(s3)); (author :full-affirmative 搭载-01(s3)); (控制-01(s4) :overlap 连线-01(s4)); (连线-01(s4) :overlap 操作-01(s4)); (document-creation-time :before 相同-01(s4)); (author :full-affirmative 控制-01(s4)); (product(s1) :same-entity 头盔(s4)); (配有-01(s5) :after 表示-01(s5)); (document-creation-time :before 研发(s5)); (研发(s5) :before 不适(s5)); (present-reference :overlap 减少-01(s5)); (author :full-affirmative 研发(s5)); (author :partial-affirmative 减少-01(s5)); (author :full-affirmative 配有-01(s5)); (指-02(s6) :after 上市-01(s6)); (author :full-affirmative 指-02(s6)); (主导-01(s7) :before 售卖-01(s7)); (售卖-01(s7) :after 定价-01(s7)); (目前(s7) :after 时(s7)) ... (24 more)
  you have, the gold does not: (推出-01(s1) :overlap 发布-01(s2)); (document-creation-time :before date-entity(s2)); (date-entity(s2) :overlap 发布-01(s2)); (推出-01(s1) :same-event 发布-01(s2)); (company(s1) :same-entity company(s2)); (product(s1) :same-entity product(s2)); (document-creation-time :overlap 搭载-01(s3)); (document-creation-time :overlap 配置-01(s3)); (document-creation-time :overlap exist-91(s3)); (document-creation-time :overlap 展示-01(s3)); (author :full-affirmative exist-91(s3)); (author :neutral-affirmative 展示-01(s3)); (product(s2) :same-entity 显示器(s3)); (document-creation-time :overlap 控制-01(s4)); (document-creation-time :overlap 连线-01(s4)); (document-creation-time :overlap 操作-01(s4)); (company(s2) :same-entity company(s4)); (显示器(s3) :same-entity 头盔(s4)); (document-creation-time :overlap 配有-01(s5)); (document-creation-time :before 表示-01(s5)); (document-creation-time :overlap 减少-01(s5)); (author :neutral-affirmative 减少-01(s5)); (company(s4) :same-entity company(s5)); (头盔(s4) :same-entity 头盔(s5)); (document-creation-time :after 上市-01(s6)); (document-creation-time :overlap identity-91(s6)); (author :full-affirmative identity-91(s6)); (company(s5) :same-entity company(s6)) ... (25 more)

## Practice document 3 (zh-t0010)

The document, one sentence per line: the sentence number, a tab, its words.

1	2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。
2	此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。
3	本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。
4	在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “ 彩礼 ” 。
5	彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。
6	不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。
7	但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。
8	这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50 万元 彩礼 钱 ， 否则 拒绝 男女 双方 结婚 的 情况 。
9	中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央 一号 文件 ， 其中 就 有 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。
10	“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 、 大操大办 等 重点 领域 突出 问题 专项 治理 。 推进 农村 丧葬 习俗 改革 。 ” —— 中共 中央 国务院 关于 做好 2023 年 全面 推进 乡村 振兴 重点 工作 的 意见
11	此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 承诺书 ， 以 抵制 “ 天价 彩礼 ” 。
12	但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存在 的 重男轻女 思想 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1f / 发布-01
    :ARG0 (s1g / government-organization
        :name (s1n / name :op1 "政府")
        :mod (s1c / country :name (s1n2 / name :op1 "中国")))
    :ARG1 (s1w / 文件
        :mod (s1d2 / date-entity :year 2023)
        :mod (s1z / 中央)
        :mod (s1y / 一号)
        :ARG0-of (s1q / 强调-01
            :ARG1 (s1r / 任务
                :mod (s1v / 振兴-01
                    :ARG1 (s1x / 乡村)
                    :aspect state))
            :aspect performance)
        :ARG0-of (s1t / 提及-01
            :mod (s1o / 其中)
            :ARG1 (s1k / 整治-01
                :ARG1 (s1p / 问题
                    :mod (s1b / 彩礼
                        :mod (s1e / 天价)
                        :place (s1u / 农村)))
                :aspect performance)
            :aspect performance))
    :temporal (s1d / date-entity :year 2023 :month 2)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2g / government-organization
        :name (s2n / name :op1 "政府")
        :mod (s2l / 地方)
        :quant (s2q / 部分))
    :ARG1 (s2w / 文件
        :ARG0-of (s2j / 禁止-01
            :ARG1 (s2s / 收取-01
                :ARG1 (s2b / 彩礼 :mod (s2e / 天价))
                :aspect performance)
            :aspect performance)
        :ARG0-of (s2y / 要求-03
            :ARG1 (s2m / 摒弃-01
                :ARG1 (s2x / 习俗
                    :mod (s2z / 这种)
                    :mod (s2l2 / 落后))
                :aspect performance)
            :aspect performance))
    :temporal (s2t / 此前)
    :mod (s2a / 也)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3d / 带-03
    :ARG0 (s3j / 记者
        :ARG3-of (s3h / have-org-role-91
            :ARG2 (s3w / newspaper :name (s3n / name :op1 "维基" :op2 "新闻"))))
    :ARG1 (s3p / person :refer-person 2nd :refer-number singular)
    :ARG2 (s3k / 了解-01
        :ARG0 s3p
        :ARG1 (s3q / 情况
            :mod (s3s / 实际)
            :topic (s3c / 彩礼
                :place (s3o / country :name (s3n2 / name :op1 "中国"))))
        :aspect performance)
    :place (s3z / 专题
        :mod (s3b / 本期)
        :mod (s3x / 新闻))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4e / exist-91
        :ARG1 (s4m / 民间
            :place (s4o / country :name (s4n / name :op1 "中国")))
        :ARG2 (s4x / 习俗
            :quant 1
            :unit (s4u / 种)
            :ARG1-of (s4i / identity-91
                :ARG2 (s4g / 给予-01
                    :ARG0 (s4r / 新郎)
                    :ARG2 (s4b / 新娘)
                    :ARG1 (s4h / and
                        :op1 (s4c1 / 财产 :quant (s4q / 一部分))
                        :op2 (s4s / 首饰))
                    :temporal (s4j / 结婚-01
                        :ARG0 (s4k / and :op1 (s4l / 男) :op2 (s4l2 / 女))
                        :aspect performance)
                    :purpose (s4p / 聘礼 :mod (s4y / 结婚-01 :aspect performance))
                    :aspect habitual)))
        :aspect state)
    :op2 (s4z / 称为-01
        :ARG1 s4x
        :ARG2 (s4c / 彩礼)
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5j / 交还-01
    :ARG1 (s5c / 彩礼)
    :ARG2 (s5r / 人 :quant 2 :mod (s5f / 夫妻))
    :mod (s5t / 通常)
    :temporal (s5h / 后 :op1 (s5w / 结婚-01 :aspect performance))
    :purpose (s5y / 用于-01
        :ARG1 s5c
        :ARG2 (s5g / 购置-01
            :ARG1 (s5a / and
                :op1 (s5k / 家具)
                :op2 (s5p / 用品 :mod (s5s / 生活)))
            :aspect performance)
        :aspect performance)
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6y / 一样-01
        :polarity -
        :ARG0 (s6c / 彩礼
            :place (s6d / 地区 :mod (s6b / 不同)))
        :mod (s6t / 通常)
        :aspect state)
    :op2 (s6j / 决定-01
        :ARG0 (s6f / 女方)
        :ARG1 (s6m / 金额)
        :temporal (s6q / 前 :op1 (s6w / 结婚-01 :aspect performance))
        :mod (s6e / 也)
        :manner (s6s / 视-01
            :ARG0 s6f
            :ARG1 (s6k / 条件 :possessor (s6n / 男方))
            :aspect performance)
        :aspect habitual)
    :op3 (s6h / 出现-01
        :ARG0 (s6r / 地区
            :quant (s6u / 大部分)
            :place (s6o / country :name (s6n2 / name :op1 "中国")))
        :ARG1 (s6x / 习俗 :mod (s6z / 这种))
        :mod (s6v / 均)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7h / have-cause-91
        :ARG1 (s7k / 困难-01
            :ARG0 (s7j / 结婚-01
                :place (s7o / country :name (s7n / name :op1 "中国"))
                :aspect performance)
            :mod (s7d / 极为)
            :aspect state)
        :ARG2 (s7a / and
            :op1 (s7c / 出现-01
                :ARG0 s7o
                :ARG1 (s7x / 现象
                    :mod (s7w / 萎缩-01
                        :ARG0 (s7r / 人口)
                        :aspect process))
                :aspect performance)
            :op2 (s7y / 均匀-01
                :polarity -
                :ARG0 (s7e / 比例 :mod (s7f / 男女))
                :aspect state))
        :temporal (s7t / 近年来)))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8h / have-cause-91
        :ARG1 (s8f / 飙升-01
            :ARG0 (s8c / 费用 :mod (s8c2 / 彩礼))
            :aspect performance)
        :ARG2 (s8q / 情况 :mod (s8z / 这些)))
    :op2 (s8d / 达到-01
        :ARG0 (s8p / 彩礼
            :mod (s8m / 平均)
            :place (s8r / 地区 :quant (s8b / 部分)))
        :ARG1 (s8y / monetary-quantity
            :quant 140000
            :unit (s8u / 元)
            :ARG0-of (s8j / 惊人-01 :aspect state))
        :aspect performance)
    :op3 (s8e / 出现-01
        :mod (s8g / 甚至)
        :ARG1 (s8s / 情况
            :ARG1-of (s8i / identity-91
                :ARG2 (s8x / and
                    :op1 (s8k / 要求-02
                        :ARG0 (s8n / 家属 :possessor (s8o / 女方))
                        :ARG1 (s8v / 男方)
                        :ARG2 (s8w / 给予-01
                            :ARG0 s8v
                            :ARG1 (s8t / 钱
                                :mod (s8t2 / 彩礼)
                                :quant (s8l / monetary-quantity
                                    :quant 500000
                                    :unit (s8u2 / 元)
                                    :mod (s8m2 / 至少)))
                            :aspect performance)
                        :aspect performance)
                    :op2 (s8l2 / 拒绝-01
                        :ARG0 s8n
                        :ARG1 (s8j2 / 结婚-01
                            :ARG0 (s8h2 / and :op1 (s8h3 / 男) :op2 (s8h4 / 女))
                            :aspect performance)
                        :mod (s8o2 / 否则)
                        :aspect performance))))
        :aspect state))

# ::snt 9
# sentence level graph:
(s9a / consecutive
    :op1 (s9s / 视-02
        :ARG0 (s9g / government-organization
            :name (s9n / name :op1 "政府")
            :mod (s9c / country :name (s9n2 / name :op1 "中国")))
        :ARG1 (s9c2 / 彩礼)
        :ARG2 (s9x / 陋习)
        :aspect state)
    :op2 (s9z / 治理-02
        :ARG0 s9g
        :ARG1 s9c2
        :ARG1-of (s9k / 开始-01)
        :mod (s9b / 便)
        :manner (s9m / 逐步)
        :temporal (s9h / 后 :op1 (s9j / 进入-01
            :ARG1 (s9d2 / date-entity :year 2000)
            :aspect performance))
        :aspect performance)
    :op3 (s9f / 发布-01
        :ARG0 s9g
        :ARG1 (s9w / 文件
            :mod (s9d3 / date-entity :year 2023)
            :mod (s9y / 中央)
            :mod (s9y2 / 一号)
            :ARG0-of (s9t / 提及-01
                :mod (s9o / 其中)
                :mod (s9j2 / 就)
                :ARG1 (s9q / 整治-01
                    :ARG1 (s9p / 问题
                        :mod (s9e / 彩礼
                            :mod (s9e2 / 天价)
                            :place (s9u / 农村)))
                    :aspect performance)
                :aspect performance))
        :temporal (s9d / date-entity :year 2023 :month 2)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10m / and
    :op1 (s10a / 健全-01
        :ARG1 (s10b / 体系
            :mod (s10c / 治理-01 :ARG1 (s10d / 乡村) :aspect process)
            :ARG1-of (s10e / 领导-01 :ARG0 (s10f / 党组织) :aspect state))
        :aspect performance)
    :op2 (s10g / 加强-01
        :ARG1 (s10h / 建设
            :mod (s10i / 文明 :mod (s10j / 精神))
            :place (s10k / 农村))
        :aspect performance)
    :op3 (s10l / 带头-01
        :ARG0 (s10n / and :op1 (s10o / 党员) :op2 (s10p / 干部))
        :ARG1 (s10q / 示范-01 :ARG0 s10n :aspect performance)
        :aspect performance)
    :op4 (s10r / 开展-01
        :ARG0 s10n
        :ARG1 (s10s / 治理-02
            :mod (s10t / 专项)
            :ARG1 (s10u / 问题
                :mod (s10v / 突出)
                :topic (s10w / 领域 :mod (s10x / 重点))
                :example (s10y / and
                    :op1 (s10z / 彩礼 :mod (s10z2 / 高价))
                    :op2 (s10z3 / 大操大办)
                    :op3 (s10z4 / 等)))
            :aspect performance)
        :manner (s10z5 / 扎实)
        :aspect performance)
    :op5 (s10z6 / 推进-01
        :ARG1 (s10z7 / 改革
            :topic (s10z8 / 习俗
                :mod (s10z9 / 丧葬)
                :place (s10za / 农村)))
        :aspect performance)
    :source (s10zb / 意见
        :possessor (s10zc / and
            :op1 (s10zd / political-organization :name (s10ze / name :op1 "中共" :op2 "中央"))
            :op2 (s10zf / government-organization :name (s10zg / name :op1 "国务院")))
        :topic (s10zh / 工作
            :mod (s10zi / 重点)
            :temporal (s10zj / date-entity :year 2023)
            :topic (s10zk / 推进-01
                :ARG1 (s10zl / 振兴-01 :ARG1 (s10zm / 乡村) :aspect state)
                :mod (s10zn / 全面)
                :aspect performance))))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11f / 发布-01
        :ARG0 (s11g / government-organization
            :name (s11n / name :op1 "政府")
            :mod (s11l / 地方)
            :quant (s11q / 有))
        :ARG1 (s11w / 文件
            :ARG0-of (s11j / 禁止-01
                :ARG1 (s11s / 收取-01
                    :ARG0 (s11r / 女方)
                    :ARG1 (s11c / 彩礼 :mod (s11e / 天价))
                    :aspect performance)
                :aspect performance))
        :temporal (s11t / 此前)
        :mod (s11b / 也)
        :aspect performance)
    :op2 (s11h / 举行-01
        :ARG0 s11g
        :ARG1 (s11k / 活动 :mod (s11m / 相关))
        :aspect performance)
    :op3 (s11p / 举办-01
        :ARG0 s11g
        :ARG1 (s11y / 婚礼 :mod (s11z / 集体))
        :place (s11u / 体育馆)
        :aspect performance)
    :op4 (s11x / 要求-02
        :ARG0 s11g
        :ARG1 s11r
        :ARG2 (s11v / 签署-01
            :ARG0 s11r
            :ARG1 (s11o / 承诺书 :mod (s11i / 公开))
            :purpose (s11d / 抵制-01
                :ARG0 s11r
                :ARG1 (s11c2 / 彩礼 :mod (s11e2 / 天价))
                :aspect performance)
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12a / and
        :op1 (s12d / 得到-01
            :polarity -
            :ARG0 (s12j / 举措 :mod (s12z / 这一))
            :ARG1 (s12e / 肯定-01 :aspect state)
            :mod (s12c / 并)
            :aspect performance)
        :op2 (s12h / 回复-03
            :ARG0 (s12w / 网民 :quant (s12q / 大部分))
            :place (s12x / 下方 :op1 (s12l / 留言 :mod (s12m / 相关)))
            :aspect performance)
        :op3 (s12r / 认为-01
            :ARG0 s12w
            :ARG1 (s12k / and
                :op1 (s12i / identity-91
                    :ARG1 s12j
                    :ARG2 (s12n / 本末倒置)
                    :aspect state)
                :op2 (s12g / 管理-01
                    :ARG0 (s12y / implicit-argument)
                    :ARG1 (s12s / 思想
                        :mod (s12t / 重男轻女)
                        :ARG1-of (s12u / 存在-01
                            :ARG0 (s12v / 民众)
                            :aspect state))
                    :temporal (s12o / 先)
                    :aspect performance))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1f)
               (s1f :overlap s1q)
               (s1f :overlap s1t)
               (s1t :overlap s1k)
               (document-creation-time :before s2f)
               (document-creation-time :overlap s3d)
               (s3d :overlap s3k)
               (document-creation-time :overlap s4e)
               (s4e :overlap s4z)
               (s4e :overlap s4g)
               (s4g :after s4j)
               (document-creation-time :overlap s5j)
               (s5j :after s5w)
               (document-creation-time :overlap s6y)
               (s6y :overlap s6j)
               (s6j :after s6w)
               (s6y :overlap s6h)
               (document-creation-time :overlap s7h)
               (document-creation-time :overlap s8h)
               (document-creation-time :before s9s)
               (s9s :after s9z)
               (s9z :after s9j)
               (document-creation-time :before s9d2)
               (s9d2 :overlap s9j)
               (s9z :after s9f)
               (document-creation-time :before s9d)
               (s9d :overlap s9f)
               (s9f :overlap s9t)
               (document-creation-time :overlap s10m)
               (document-creation-time :before s11f)
               (s11f :overlap s11h)
               (s11h :overlap s11p)
               (s11p :overlap s11x)
               (document-creation-time :before s12d)
               (s12d :overlap s12h)
               (s12h :overlap s12r))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1q)
            (author :full-affirmative s1t)
            (author :full-affirmative s1k)
            (author :full-affirmative s2f)
            (author :full-affirmative s2j)
            (author :full-affirmative s2s)
            (author :full-affirmative s2y)
            (author :full-affirmative s2m)
            (author :full-affirmative s3d)
            (author :full-affirmative s3k)
            (author :full-affirmative s4e)
            (author :full-affirmative s4g)
            (author :full-affirmative s4j)
            (author :full-affirmative s4z)
            (author :full-affirmative s5j)
            (author :full-affirmative s5w)
            (author :full-affirmative s5y)
            (author :full-affirmative s5g)
            (author :full-negative s6y)
            (author :full-affirmative s6j)
            (author :full-affirmative s6w)
            (author :full-affirmative s6s)
            (author :full-affirmative s6h)
            (author :full-affirmative s7k)
            (author :full-affirmative s7c)
            (author :full-negative s7y)
            (author :full-affirmative s7w)
            (author :full-affirmative s8f)
            (author :full-affirmative s8d)
            (author :full-affirmative s8e)
            (author :full-affirmative s8k)
            (author :full-affirmative s8w)
            (author :full-affirmative s8l2)
            (author :full-affirmative s9s)
            (author :full-affirmative s9z)
            (author :full-affirmative s9j)
            (author :full-affirmative s9f)
            (author :full-affirmative s9t)
            (author :full-affirmative s9q)
            (author :full-affirmative s10a)
            (author :full-affirmative s10g)
            (author :full-affirmative s10l)
            (author :full-affirmative s10q)
            (author :full-affirmative s10r)
            (author :full-affirmative s10s)
            (author :full-affirmative s10z6)
            (author :full-affirmative s11f)
            (author :full-affirmative s11j)
            (author :full-affirmative s11s)
            (author :full-affirmative s11h)
            (author :full-affirmative s11p)
            (author :full-affirmative s11x)
            (author :full-affirmative s11v)
            (author :full-affirmative s11d)
            (author :full-negative s12d)
            (author :full-affirmative s12h)
            (author :full-affirmative s12r)
            (author :full-affirmative s12i)
            (author :partial-affirmative s12g))
    :coref ((s1b :same-entity s2b)
            (s2b :same-entity s3c)
            (s3c :same-entity s4c)
            (s4c :same-entity s5c)
            (s5c :same-entity s6c)
            (s6c :same-entity s8c2)
            (s8c2 :same-entity s9c2)
            (s9c2 :same-entity s11c)
            (s2x :same-entity s4x)
            (s4x :same-entity s6x)
            (s1g :same-entity s9g)
            (s2g :same-entity s11g)
            (s1w :same-entity s9w)
            (s1k :same-event s9q)
            (s1f :same-event s9f)
            (s1p :same-entity s9p)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1f / 发布-01
    :ARG0 (s1g / government-organization
        :name (s1n / name :op1 "政府")
        :mod (s1c / country :name (s1n2 / name :op1 "中国")))
    :ARG1 (s1w / 文件
        :mod (s1k / 中央)
        :mod (s1j / 一号)
        :temporal (s1y / date-entity :year 2023)
        :ARG0-of (s1q / 强调-01
            :ARG1 (s1r / 任务
                :mod (s1z / 振兴-01
                    :ARG1 (s1x / 乡村)
                    :aspect process))
            :aspect performance)
        :ARG0-of (s1t / 提及-01
            :ARG1 (s1h / 整治-01
                :ARG1 (s1p / 问题
                    :topic (s1b / 彩礼
                        :mod (s1a / 天价))
                    :place (s1v / 农村))
                :aspect performance)
            :mod (s1m / 其中)
            :aspect performance))
    :temporal (s1d / date-entity :year 2023 :month 2)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2f / 发布-01
    :ARG0 (s2g / 政府
        :mod (s2l / 地方)
        :quant (s2b / 部分))
    :ARG1 (s2w / 文件
        :ARG0-of (s2j / 禁止-01
            :ARG1 (s2s / 收取-01
                :ARG1 (s2c / 彩礼
                    :mod (s2t / 天价))
                :aspect habitual)
            :aspect habitual)
        :ARG0-of (s2y / 要求-02
            :ARG2 (s2p / 摒弃-01
                :ARG1 (s2x / 习俗
                    :mod (s2z / 这种)
                    :mod (s2lh / 落后))
                :aspect habitual)
            :aspect habitual))
    :temporal (s2q / 此前)
    :mod (s2e / 也)
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3d / 带-01
    :ARG0 (s3r / 记者
        :ARG3-of (s3o / have-org-role-91
            :ARG2 (s3w / newspaper
                :name (s3n / name :op1 "维基" :op2 "新闻"))))
    :ARG1 (s3p / person :refer-person 2nd :refer-number singular)
    :ARG2 (s3u / 了解-01
        :ARG0 s3p
        :ARG1 (s3q / 情况
            :mod (s3s / 实际)
            :topic (s3c / 彩礼
                :place (s3k / country :name (s3n2 / name :op1 "中国"))))
        :aspect process)
    :place (s3z / 专题
        :mod (s3b / 本期)
        :mod (s3x / 新闻))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / and
    :op1 (s4e / exist-91
        :ARG1 (s4m / 民间
            :place (s4k / country :name (s4n / name :op1 "中国")))
        :ARG2 (s4x / 习俗
            :quant 1
            :unit (s4u / 种))
        :aspect state)
    :op2 (s4g / 给予-01
        :ARG0 (s4h / 新郎)
        :ARG2 (s4i / 新娘)
        :ARG1 (s4o / or
            :op1 (s4c / 财产
                :quant (s4q / 一部分))
            :op2 (s4s / 首饰))
        :temporal (s4t / 结婚-01
            :ARG0 (s4y / 男女)
            :aspect habitual)
        :purpose (s4z / 作为-01
            :ARG2 (s4p / 聘礼
                :mod (s4j / 结婚))
            :aspect habitual)
        :aspect habitual)
    :op3 (s4v / 称为-01
        :ARG1 (s4x2 / 习俗
            :mod (s4d / 这种))
        :ARG2 (s4l / 彩礼)
        :aspect state))

# ::snt 5
# sentence level graph:
(s5j / 交还-01
    :ARG1 (s5c / 彩礼)
    :ARG2 (s5r / 人
        :quant 2
        :ARG1-of (s5i / identity-91
            :ARG2 (s5f / 夫妻)))
    :frequency (s5t / 通常)
    :temporal (s5h / 后
        :op1 (s5m / 婚))
    :purpose (s5y / 用于-01
        :ARG1 s5c
        :ARG2 (s5g / 购置-01
            :ARG1 (s5o / or
                :op1 (s5a / 家具)
                :op2 (s5p / 用品
                    :mod (s5s / 生活)))
            :aspect habitual)
        :aspect habitual)
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6y / 一样-01
        :polarity -
        :ARG0 (s6c / 彩礼
            :possessor (s6d / 地区
                :mod (s6b / 不同)))
        :frequency (s6t / 通常)
        :aspect state)
    :op2 (s6j / 决定-01
        :ARG0 (s6f / 女方)
        :ARG1 (s6m / 金额)
        :manner (s6s / 视-01
            :ARG0 s6f
            :ARG1 (s6k / 条件
                :possessor (s6n / 男方))
            :aspect habitual)
        :temporal (s6q / 前
            :op1 (s6h / 结婚-01
                :aspect habitual))
        :mod (s6e / 也)
        :aspect habitual)
    :op3 (s6o / 出现-01
        :ARG0 (s6r / 地区
            :quant (s6l / 大部分)
            :place (s6z / country :name (s6n2 / name :op1 "中国")))
        :ARG1 (s6x / 习俗
            :mod (s6w / 这种))
        :mod (s6v / 均)
        :aspect state))

# ::snt 7
# sentence level graph:
(s7b / but-91
    :ARG1 (s7h / have-cause-91
        :ARG1 (s7k / 困难-01
            :ARG0 (s7j / 结婚-01
                :place (s7c2 / country :name (s7n2 / name :op1 "中国"))
                :aspect process)
            :degree intensifier
            :aspect state)
        :ARG2 (s7a / and
            :op1 (s7e / 出现-01
                :ARG0 (s7c / country :name (s7n / name :op1 "中国"))
                :ARG1 (s7x / 现象
                    :mod (s7w / 萎缩-01
                        :ARG1 (s7r / 人口)
                        :aspect process))
                :aspect process)
            :op2 (s7y / 均匀-01
                :polarity -
                :ARG1 (s7p / 比例
                    :mod (s7m / 男女))
                :aspect state))
        :temporal (s7t / 来
            :op1 (s7q / 近年))))

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8c / 促使-01
        :ARG0 (s8q / 情况
            :mod (s8t / 这些))
        :ARG1 (s8f / 费用
            :mod (s8l / 彩礼))
        :ARG2 (s8s / 飙升-01
            :ARG0 s8f
            :aspect process)
        :aspect performance)
    :op2 (s8d / 达到-01
        :ARG0 (s8p / 彩礼
            :mod (s8v / 平均)
            :place (s8r / 地区
                :quant (s8b / 部分)))
        :ARG1 (s8m / monetary-quantity
            :quant 140000
            :unit (s8u / 元)
            :mod (s8j / 惊人))
        :aspect performance)
    :op3 (s8e / 出现-01
        :ARG1 (s8g / 情况
            :ARG1-of (s8i / identity-91
                :ARG2 (s8x / and
                    :op1 (s8y / 要求-02
                        :ARG0 (s8h / 家属
                            :mod (s8n / 女方))
                        :ARG1 (s8o / 男方)
                        :ARG2 (s8z / 给予-01
                            :ARG0 s8o
                            :ARG1 (s8k / 钱
                                :mod (s8l2 / 彩礼)
                                :quant 500000
                                :unit (s8u2 / 元)
                                :mod (s8w / 至少))
                            :aspect performance)
                        :aspect performance)
                    :op2 (s8j2 / 拒绝-01
                        :ARG0 s8h
                        :ARG1 (s8k2 / 结婚-01
                            :ARG0 (s8m2 / 人
                                :mod (s8n2 / 男女)
                                :mod (s8s2 / 双方))
                            :aspect performance)
                        :mod (s8o2 / 否则)
                        :aspect performance))))
        :mod (s8r2 / 甚至)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9c / consecutive
    :op1 (s9s / 视-02
        :ARG0 (s9g / government-organization
            :name (s9n / name :op1 "政府")
            :mod (s9k / country :name (s9n2 / name :op1 "中国")))
        :ARG1 (s9b / 彩礼)
        :ARG2 (s9l / 陋习)
        :aspect state)
    :op2 (s9z / 治理-02
        :ARG0 s9g
        :ARG1 s9b
        :temporal (s9h / 后
            :op1 (s9j / 进入-01
                :ARG1 (s9d / date-entity :year 2000)
                :aspect performance))
        :mod (s9m / 便)
        :manner (s9x / 逐步)
        :ARG1-of (s9o / 开始-01)
        :aspect process)
    :op3 (s9f / 发布-01
        :ARG0 s9g
        :ARG1 (s9w / 文件
            :mod (s9y / 中央)
            :mod (s9i / 一号)
            :temporal (s9e / date-entity :year 2023)
            :ARG0-of (s9t / 提及-01
                :ARG1 (s9r / 整治-01
                    :ARG1 (s9p / 问题
                        :topic (s9q / 彩礼
                            :mod (s9a / 天价))
                        :place (s9v / 农村))
                    :aspect performance)
                :mod (s9u / 其中)
                :mod (s9jj / 就)
                :aspect performance))
        :temporal (s9dd / date-entity :year 2023 :month 2)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 健全-01
        :ARG1 (s10c / 体系
            :topic (s10d / 治理-01
                :ARG1 (s10e / 乡村)
                :aspect process)
            :ARG1-of (s10f / 领导-01
                :ARG0 (s10g / 党组织)
                :aspect state))
        :aspect performance)
    :op2 (s10h / 加强-01
        :ARG1 (s10i / 建设
            :mod (s10j / 文明
                :mod (s10k / 精神))
            :topic (s10l / 农村))
        :aspect performance)
    :op3 (s10m / 示范-01
        :ARG0 (s10n / and
            :op1 (s10o / 党员)
            :op2 (s10p / 干部))
        :manner (s10q / 带头)
        :aspect performance)
    :op4 (s10r / 开展-01
        :ARG0 s10n
        :ARG1 (s10s / 治理-02
            :ARG1 (s10t / 问题
                :mod (s10u / 突出)
                :place (s10v / 领域
                    :mod (s10w / 重点))
                :example (s10x / and
                    :op1 (s10y / 彩礼
                        :mod (s10z / 高价))
                    :op2 (s10aa / 大操大办)
                    :op3 (s10ab / 等)))
            :mod (s10ac / 专项)
            :aspect performance)
        :manner (s10ad / 扎实)
        :aspect performance)
    :op5 (s10ae / 推进-01
        :ARG1 (s10af / 改革
            :ARG1 (s10ag / 习俗
                :mod (s10ah / 丧葬)
                :topic (s10ai / 农村)))
        :aspect performance)
    :source (s10aj / 意见
        :possessor (s10ak / and
            :op1 (s10al / political-party
                :name (s10am / name :op1 "中共" :op2 "中央"))
            :op2 (s10an / government-organization
                :name (s10ao / name :op1 "国务院")))
        :topic (s10ap / 做好-01
            :ARG1 (s10aq / 工作
                :mod (s10ar / 重点)
                :topic (s10as / 推进-01
                    :ARG1 (s10at / 振兴-01
                        :ARG1 (s10au / 乡村))
                    :mod (s10av / 全面)
                    :temporal (s10aw / date-entity :year 2023))))))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / 发布-01
        :ARG0 (s11c / 政府
            :mod (s11d / 地方))
        :ARG1 (s11e / 文件)
        :temporal (s11f / 此前)
        :mod (s11g / 也)
        :aspect performance)
    :op2 (s11h / 举行-01
        :ARG0 s11c
        :ARG1 (s11i / 活动
            :mod (s11j / 相关))
        :aspect performance)
    :op3 (s11k / 禁止-01
        :ARG0 s11c
        :ARG1 (s11l / 收取-01
            :ARG0 (s11m / 女方)
            :ARG1 (s11n / 彩礼
                :mod (s11o / 天价))
            :aspect habitual)
        :aspect habitual)
    :op4 (s11p / 举办-01
        :ARG1 (s11q / 婚礼
            :mod (s11r / 集体))
        :place (s11s / 体育馆)
        :mod (s11t / 并)
        :aspect performance)
    :op5 (s11u / 要求-02
        :ARG1 s11m
        :ARG2 (s11v / 签署-01
            :ARG0 s11m
            :ARG1 (s11w / 承诺书
                :mod (s11x / 公开))
            :purpose (s11y / 抵制-01
                :ARG1 (s11z / 彩礼
                    :mod (s11aa / 天价))
                :aspect habitual)
            :aspect habitual)
        :aspect habitual))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12a / and
        :op1 (s12c / 得到-01
            :polarity -
            :ARG0 (s12d / 举措
                :mod (s12e / 这)
                :quant 1)
            :ARG1 (s12f / 肯定-01
                :aspect state)
            :mod (s12g / 并)
            :aspect state)
        :op2 (s12h / 回复-03
            :ARG0 (s12i / 网民
                :quant (s12j / 大部分))
            :place (s12k / 下方
                :op1 (s12l / 留言
                    :mod (s12m / 相关)))
            :aspect performance)
        :op3 (s12n / 认为-01
            :ARG0 s12i
            :ARG1 (s12o / and
                :op1 (s12p / identity-91
                    :ARG1 s12d
                    :ARG2 (s12q / 本末倒置)
                    :aspect state)
                :op2 (s12r / 管理-01
                    :ARG1 (s12s / 思想
                        :mod (s12t / 重男轻女)
                        :ARG1-of (s12u / 存在-01
                            :place (s12v / 中
                                :op1 (s12w / 民众))))
                    :mod (s12x / 先)
                    :aspect performance))
            :aspect state)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1d)
               (s1d :overlap s1f)
               (document-creation-time :before s1y)
               (s1f :overlap s1q)
               (s1f :overlap s1t)
               (s1f :after s2f)
               (document-creation-time :after s3d)
               (document-creation-time :overlap s4e)
               (document-creation-time :overlap s4g)
               (document-creation-time :overlap s5j)
               (document-creation-time :overlap s6y)
               (document-creation-time :overlap s7h)
               (document-creation-time :overlap s8c)
               (document-creation-time :overlap s9s)
               (document-creation-time :overlap s9z)
               (document-creation-time :before s9dd)
               (document-creation-time :before s9d)
               (document-creation-time :before s9e)
               (s9dd :overlap s9f)
               (document-creation-time :overlap s10b)
               (document-creation-time :before s11b)
               (document-creation-time :before s12c))
    :modal ((root :modal author)
            (author :full-affirmative s1f)
            (author :full-affirmative s1q)
            (author :full-affirmative s1t)
            (author :full-affirmative s1h)
            (author :full-affirmative s2f)
            (author :full-affirmative s2j)
            (author :full-affirmative s2s)
            (author :full-affirmative s2y)
            (author :full-affirmative s2p)
            (author :full-affirmative s3d)
            (author :full-affirmative s3u)
            (author :full-affirmative s4e)
            (author :full-affirmative s4g)
            (author :full-affirmative s4t)
            (author :full-affirmative s4z)
            (author :full-affirmative s4v)
            (author :full-affirmative s5j)
            (author :full-affirmative s5y)
            (author :full-affirmative s5g)
            (author :full-negative s6y)
            (author :full-affirmative s6j)
            (author :full-affirmative s6s)
            (author :full-affirmative s6h)
            (author :full-affirmative s6o)
            (author :full-affirmative s7h)
            (author :full-affirmative s7k)
            (author :full-affirmative s7e)
            (author :full-negative s7y)
            (author :full-affirmative s8c)
            (author :full-affirmative s8s)
            (author :full-affirmative s8d)
            (author :full-affirmative s8e)
            (author :full-affirmative s8y)
            (author :full-affirmative s8z)
            (author :full-affirmative s8j2)
            (author :full-affirmative s9s)
            (author :full-affirmative s9z)
            (author :full-affirmative s9f)
            (author :full-affirmative s9t)
            (author :full-affirmative s9r)
            (author :full-affirmative s10b)
            (author :full-affirmative s10h)
            (author :full-affirmative s10m)
            (author :full-affirmative s10r)
            (author :full-affirmative s10ae)
            (author :full-affirmative s11b)
            (author :full-affirmative s11h)
            (author :full-affirmative s11k)
            (author :full-affirmative s11l)
            (author :full-affirmative s11p)
            (author :full-affirmative s11u)
            (author :full-affirmative s11v)
            (author :full-affirmative s11y)
            (author :full-negative s12c)
            (author :full-affirmative s12h)
            (author :full-affirmative s12n)
            (author :full-affirmative s12p)
            (author :partial-affirmative s12r))
    :coref ((s1g :same-entity s9g)
            (s1f :same-event s9f)
            (s1w :same-entity s9w)
            (s1b :same-entity s2c)
            (s2c :same-entity s3c)
            (s3c :same-entity s4l)
            (s4l :same-entity s5c)
            (s5c :same-entity s6c)
            (s6c :same-entity s8f)
            (s8f :same-entity s9b)
            (s9b :same-entity s11n)
            (s2x :same-entity s4x2)
            (s4x2 :same-entity s6x)
            (s2f :same-event s11b)
            (s2j :same-event s11k)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1x / 发布-01
    :ARG0 (s1g / government-organization
        :name (s1n / name
            :op1 "政府")
        :possessor-of (s1c2 / country
            :name (s1n3 / name
                :op1 "中国")))
    :ARG1 (s1x4 / 文件
        :mod (s1x5 / 中央)
        :mod (s1x6 / 一号)
        :mod (s1d / date-entity
            :year 2023)
        :ARG1-of (s1x2 / 提及-01
            :ARG2-of (s1x3 / 整治-01
                :ARG1 (s1x12 / 问题
                    :mod (s1x13 / 农村)
                    :mod (s1x14 / 彩礼
                        :mod (s1x15 / 天价)))
                :mod (s1x11 / 要)
                :aspect performance)
            :aspect state))
    :time (s1d2 / date-entity
        :year 2023
        :month 2)
    :purpose (s1x7 / 强调-01
        :ARG1 (s1x8 / 任务
            :mod (s1x9 / 振兴-01
                :ARG1 (s1x10 / 乡村)
                :aspect imperfective))
        :aspect state)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 发布-01
        :ARG0 (s2g2 / government-organization
            :name (s2n / name
                :op1 "政府")
            :mod (s2x7 / 地方)
            :quant (s2x8 / 部分))
        :ARG1 (s2d / 文件)
        :aspect performance)
    :op2 (s2x2 / 禁止-01
        :ARG1 (s2x3 / 收取-01
            :ARG1 (s2c / 彩礼
                :mod (s2p2 / 天价))
            :aspect performance)
        :place (s2s2 / s2d)
        :aspect state)
    :op3 (s2x4 / 要求-01
        :ARG1 (s2x5 / 摒弃-01
            :ARG1 (s2c2 / 习俗
                :mod (s2a2 / 落后)
                :mod (s2d2 / 这种))
            :aspect performance)
        :place (s2s / s2d)
        :aspect performance)
    :temporal (s2x6 / 此前))

# ::snt 3
# sentence level graph:
(s3x / 带-01
    :ARG0 (s3x2 / 记者
        :ARG1-of (s3h / have-rel-role-91
            :ARG2 (s3n2 / newspaper
                :name (s3n3 / name
                    :op1 "维基"))))
    :ARG1 (s3x5 / 了解-01
        :ARG0 s3x2
        :ARG1 (s3x6 / 情况
            :mod (s3x7 / 实际)
            :topic (s3x8 / 彩礼
                :mod (s3c / country
                    :name (s3n / name
                        :op1 "中国"))))
        :aspect process)
    :ARG2 (s3p / person
        :name (s3n4 / name
            :op1 "您")
        :refer-person "2nd")
    :mod (s3x11 / 将)
    :topic (s3x12 / 专题
        :mod (s3x13 / 新闻
            :mod (s3x14 / 本期)))
    :aspect process)

# ::snt 4
# sentence level graph:
(s4a2 / and
    :op1 (s4h / have-91
        :ARG1 (s4x / 习俗
            :unit (s4x2 / 种)
            :quant 1
            :ARG1-of (s4x15 / 称为-01
                :ARG2 (s4n2 / name
                    :ARG2 (s4x16 / 彩礼))
                :aspect habitual
                :mode imperative))
        :aspect habitual
        :place (s4x6 / 民间
            :mod (s4c / country
                :name (s4n / name
                    :op1 "中国"))))
    :op2 (s4x17 / 给予-01
        :ARG0 (s4x11 / 新郎)
        :ARG1 (s4x10 / 新娘)
        :ARG2 (s4a / and
            :op1 (s4x7 / 财产
                :quant (s4x8 / 一部分))
            :op2 (s4x9 / 首饰))
        :purpose (s4x12 / 聘礼
            :mod (s4x13 / 结婚))
        :temporal (s4x3 / 时
            :op1 (s4x4 / 结婚-01
                :ARG0 (s4x5 / 男女)))
        :aspect habitual))

# ::snt 5
# sentence level graph:
(s5x / 交还-01
    :ARG1 (s5x2 / 彩礼)
    :ARG2 (s5p / person
        :name (s5n / name
            :op1 "人")
        :quant 2
        :mod (s5x3 / 夫妻))
    :temporal (s5x5 / 婚后)
    :purpose (s5x6 / 用于-01
        :ARG1-of (s5x4 / 购置-01
            :ARG1-of (s5a2 / and
                :op1 (s5x12 / 家具)
                :op2 (s5x7 / 用品
                    :mod (s5x8 / 生活)))
            :aspect habitual))
    :aspect habitual)

# ::snt 6
# sentence level graph:
(s6a / and-91
    :op1 (s6x20 / 一样-01
        :ARG1 (s6x2 / 彩礼
            :place (s6x3 / 地区
                :mod (s6x / 不同)))
        :manner (s6x4 / 通常)
        :aspect habitual)
    :op2 (s6x5 / 决定-01
        :ARG0 (s6x6 / 女方)
        :ARG1 (s6x7 / 金额)
        :temporal (s6x11 / 前
            :op1 (s6x21 / 结婚))
        :mod (s6x13 / 也)
        :aspect performance
        :manner (s6x8 / 视-01
            :ARG0 s6x6
            :ARG1 (s6x9 / 条件
                :possessor-of (s6x10 / 男方))
            :aspect habitual))
    :op3 (s6x14 / 出现-01
        :ARG1 (s6x15 / 习俗
            :mod (s6x16 / 这种))
        :place (s6x17 / 地区
            :mod (s6c / country
                :name (s6n / name
                    :op1 "中国")
                :mod (s6x12 / 大部分)))
        :aspect habitual))

# ::snt 7
# sentence level graph:
(s7c / 导致-01
    :cause (s7a / and
        :op1 (s7x / 出现-01
            :ARG1 (s7x2 / 现象
                :mod (s7x5 / 萎缩
                    :ARG0 (s7x16 / 人口)
                    :aspect performance))
            :temporal (s7x3 / 来
                :op1 (s7x4 / 近年))
            :place (s7c2 / country
                :name (s7n3 / name
                    :op1 "中国"))
            :aspect performance)
        :op2 (s7x6 / 均匀-01
            :ARG1 (s7x10 / 比例
                :mod (s7x11 / 男女))
            :aspect state))
    :effect (s7x12 / 困难-01
        :ARG1 (s7x14 / 结婚
            :place (s7c3 / country
                :name (s7n / name
                    :op1 "中国")))
        :ARG2-of (s7h / have-degree-91
            :ARG1 s7x14)
        :aspect habitual)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8a / and
    :op1 (s8x / 促使-01
        :ARG0 (s8x2 / 情况
            :mod (s8x3 / 这些))
        :ARG1 (s8x4 / 飙升-01
            :ARG0 (s8x5 / 费用
                :possessor (s8x6 / 彩礼)))
        :aspect performance)
    :op2 (s8x7 / 达到-01
        :ARG1 (s8m / monetary-quantity
            :unit (s8x9 / 万元)
            :quant 14
            :mod (s8x10 / 惊人))
        :theme (s8x8 / 彩礼
            :possessor (s8x11 / 地区
                :mod (s8x12 / 部分))
            :mod (s8x13 / 平均))
        :aspect performance)
    :op3 (s8x14 / 出现-01
        :ARG0 s8x11
        :ARG1 (s8x15 / 要求-01
            :ARG0 (s8x16 / 家属
                :mod (s8x17 / 女方))
            :ARG1 (s8x18 / 男方)
            :ARG2 (s8x19 / 给予-01
                :ARG1 (s8m2 / monetary-quantity
                    :quant 50
                    :unit (s8x20 / 万元)
                    :mod (s8x21 / 彩礼))
                :aspect process)
            :aspect performance)
        :reason (s8x22 / 拒绝-01
            :ARG0 s8x16
            :theme (s8x23 / 情况
                :mod (s8x24 / 结婚-01
                    :ARG0 (s8x25 / 男女
                        :mod (s8x26 / 双方))
                    :aspect state))
            :aspect process)
        :aspect performance))

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9x / 视-01
        :ARG0 (s9g2 / government-organization
            :name (s9n3 / name
                :op1 "政府")
            :mod (s9c / country
                :name (s9n / name
                    :op1 "中国")))
        :ARG1 (s9x2 / 彩礼)
        :ARG2 (s9x3 / 陋习)
        :aspect state)
    :op2 (s9x6 / 治理-02
        :time (s9x7 / 进入-01
            :op1 (s9x9 / 后)
            :year 2000)
        :manner (s9x10 / 逐步)
        :aspect activity)
    :op3 (s9x4 / 发布-01
        :ARG0 s9g2
        :ARG1 (s9l / literature
            :name (s9n2 / name
                :op1 "中央一号文件")
            :time (s9d / date-entity
                :year 2023))
        :time (s9d2 / date-entity
            :year 2023
            :month 2)
        :aspect performance)
    :op4 (s9x8 / 提及-01
        :ARG0 (s9s / s9d)
        :ARG1 (s9x12 / 整治-01
            :ARG1 (s9x5 / 问题
                :mod (s9x11 / 彩礼
                    :quote (s9x13 / 天价)))
            :aspect performance)
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10x33 / 健全-01
        :ARG1 (s10x6 / 体系
            :mod (s10x7 / 领导-01
                :ARG0 (s10x8 / 党组织)
                :aspect state)
            :mod (s10x11 / 治理
                :ARG1 (s10x10 / 乡村)
                :aspect process))
        :aspect process)
    :op2 (s10x / 加强-01
        :ARG1 (s10x2 / 建设-01
            :mod (s10x3 / 文明
                :mod (s10x4 / 精神))
            :place (s10x5 / 农村))
        :aspect process)
    :op3 (s10a2 / and
        :op1 (s10x25 / 带头-01
            :ARG0 (s10a3 / and
                :op1 (s10x13 / 党员)
                :op2 (s10x14 / 干部))
            :ARG1 (s10x26 / 示范)
            :aspect process)
        :op2 (s10x9 / 开展-01
            :ARG0 (s10s2 / s10a3)
            :ARG1 (s10x15 / 治理-01
                :ARG1 (s10x17 / 问题
                    :example (s10a4 / and
                        :op1 (s10x20 / 彩礼
                            :mod (s10x21 / 高价))
                        :op2 (s10x18 / 大操大办))
                    :place (s10x22 / 领域
                        :mod (s10x23 / 重点))
                    :mod (s10x24 / 突出))
                :mod (s10x16 / 专项)
                :aspect process)
            :manner (s10x12 / 扎实)
            :aspect process))
    :op4 (s10x28 / 推进-01
        :ARG1 (s10x29 / 改革-01
            :ARG1 (s10x30 / 习俗
                :mod (s10x31 / 丧葬))
            :place (s10x32 / 农村)
            :aspect imperfective)
        :aspect process)
    :op5 (s10i3 / identity-91
        :ARG1 (s10x19 / 意见
            :aspect state)
        :ARG2 (s10x27 / 关于
            :ARG1 (s10x34 / 做好-01
                :ARG0 (s10g / government-organization
                    :name (s10n / name
                        :op1 "中共"
                        :op2 "中央"
                        :op3 "国务院"))
                :ARG1 (s10x35 / 工作
                    :ARG1-of (s10i2 / identity-91
                        :ARG2 (s10x36 / 推进-01
                            :ARG0 (s10s / s10g)
                            :ARG1 (s10x37 / 振兴
                                :mod (s10x38 / 乡村))
                            :mod (s10x39 / 全面)
                            :time (s10d / date-entity
                                :year 2023)
                            :aspect imperfective))
                    :mod (s10x40 / 重点))
                :aspect process))
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11a2 / and
        :op1 (s11x / 发布-01
            :ARG0 (s11g / 政府
                :mod (s11l / 地方))
            :ARG1 (s11d / 文件)
            :aspect performance)
        :op2 (s11x2 / 举行-01
            :ARG0 s11g
            :ARG1 (s11a3 / 活动
                :mod (s11r / 相关))
            :aspect performance)
        :op3 (s11x3 / 禁止-01
            :ARG0 s11g
            :ARG1 (s11x4 / 收取-01
                :ARG0 (s11p2 / person
                    :mod (s11x12 / 女方))
                :ARG1 (s11x10 / 彩礼
                    :mod (s11x11 / 天价))
                :aspect performance)
            :aspect state)
        :temporal (s11x9 / 此前))
    :op2 (s11x5 / 举办-01
        :ARG1 (s11w2 / 婚礼
            :mod (s11c2 / 集体))
        :place (s11g2 / 体育馆)
        :aspect performance)
    :op3 (s11x6 / 要求-01
        :ARG0 s11g
        :ARG1 (s11x7 / 签署-01
            :ARG0 (s11p / person
                :mod (s11x14 / 女方))
            :ARG1 (s11d2 / 承诺书
                :mod (s11o / 公开)))
        :purpose (s11x8 / 抵制-01
            :ARG1 (s11m / 彩礼
                :mod (s11x13 / 天价))
            :aspect performance)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12c / but-91
    :ARG1 (s12x / 得到-01
        :ARG0 (s12x2 / 举措
            :mod (s12x3 / 这)
            :quant 1)
        :ARG1 (s12x4 / 肯定)
        :polarity -
        :aspect performance)
    :ARG2 (s12a / and
        :op1 (s12x5 / 回复-01
            :ARG0 (s12x6 / 网民
                :quant (s12x7 / 大部分))
            :ARG1 (s12x8 / 举措
                :mod (s12x9 / 这)
                :quant 1
                :ARG0-of (s12x20 / 本末倒置
                    :aspect performance))
            :place (s12x10 / 下方
                :part (s12x11 / 留言
                    :mod (s12x12 / 相关)))
            :aspect performance)
        :op2 (s12x13 / 管理-01
            :ARG1 (s12x14 / 思想
                :ARG1-of (s12x16 / 存在-01
                    :place (s12x17 / 中
                        :part (s12x18 / 民众))
                    :aspect state)
                :aspect state
                :ARG1-of (s12i2 / identity-91
                    :ARG2 (s12x15 / 重男轻女)
                    :aspect state))
            :temporal (s12x19 / 先)
            :aspect performance)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (s1x :contained s1x7)
        (s1x :contained s1d2)
        (s1x :after s1x11)
        (s1x :overlap s1x2)
        (s1x2 :overlap s1x3)
        (s1x :after s1x9)
        (s1x :after s1x3)
        (s2x :after s2x2)
        (s2x2 :overlap s2x4)
        (document-creation-time :before s2x)
        (s2x4 :overlap s2x5)
        (s2x2 :after s2x3)
        (s2x :overlap s2x4)
        (document-creation-time :after s3x5)
        (s3x :overlap s3x5)
        (s4x4 :contained s4x17)
        (s5x :after s5x4)
        (s5x5 :contained s5x)
        (document-creation-time :before s6x14)
        (s6x11 :contained s6x5)
        (s6x5 :after s6x14)
        (present-reference :overlap s6x20)
        (s7x :overlap s7x6)
        (s7x :after s7x14)
        (s7x3 :contained s7x)
        (s7x4 :contained s7x12)
        (s7x3 :contained s7x5)
        (s8x4 :overlap s8x7)
        (s8x4 :contained s8x14)
        (s8x14 :contained s8x19)
        (s8x19 :overlap s8x22)
        (document-creation-time :before s8x4)
        (document-creation-time :before s8x)
        (s8x14 :overlap s8x19)
        (s9x6 :contained s9x4)
        (s9x4 :overlap s9x8)
        (s9x7 :contained s9x6)
        (s9x4 :after s9x12)
        (document-creation-time :before s9x)
        (s9x :after s9x6)
        (s10x33 :overlap s10x)
        (s10x33 :overlap s10x25)
        (document-creation-time :before s10x33)
        (s10x33 :overlap s10x7)
        (s10x7 :overlap s10x11)
        (s10x :overlap s10x2)
        (s11x :overlap s11x2)
        (s11x9 :contained s11x)
        (document-creation-time :before s11x)
        (s11x :after s11x4)
        (s11x4 :overlap s11x5)
        (s11x :contained s11x7)
        (s11x6 :contained s11x8)
        (s12x5 :overlap s12x13)
        (s12x :after s12x5))
    :modal ((author :full-affirmative s1x)
        (root :modal author)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x2)
        (author :full-affirmative s1x9)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :full-affirmative s2x3)
        (author :full-affirmative s2x2)
        (author :full-affirmative s2x5)
        (author :full-affirmative s2x4)
        (author :full-affirmative s2x4)
        (root :modal author)
        (author :full-affirmative s3x5)
        (author :full-affirmative s3x)
        (author :partial-affirmative s3x5)
        (root :modal author)
        (author :full-affirmative s4x15)
        (author :full-affirmative s4h)
        (author :full-affirmative s4x17)
        (author :neutral-affirmative s4x5)
        (author :partial-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s5x4)
        (author :full-affirmative s5x)
        (author :partial-affirmative s5x4)
        (root :modal author)
        (author :full-negative s6x20)
        (author :full-affirmative s6x5)
        (author :full-affirmative s6x8)
        (author :full-affirmative s6x14)
        (author :partial-affirmative s6x14)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x6)
        (root :modal author)
        (author :full-affirmative s7x5)
        (author :full-affirmative s7x)
        (author :full-negative s7x6)
        (author :full-affirmative s7x12)
        (author :full-affirmative s7c)
        (author :partial-negative s7x14)
        (author :full-affirmative s8x4)
        (author :full-affirmative s8x7)
        (root :modal author)
        (author :full-affirmative s8x)
        (author :full-affirmative s8x19)
        (author :full-affirmative s8x15)
        (author :full-affirmative s8x24)
        (author :full-affirmative s8x22)
        (author :partial-affirmative s8x14)
        (author :full-negative s8x24)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x4)
        (root :modal author)
        (author :full-affirmative s9x)
        (author :full-affirmative s9x6)
        (author :full-affirmative s9x12)
        (author :full-affirmative s9x8)
        (author :full-affirmative s9x8)
        (author :full-affirmative s10x33)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s10x7)
        (author :full-affirmative s10x11)
        (author :full-affirmative s10x33)
        (author :full-affirmative s10x25)
        (author :full-affirmative s10x9)
        (author :full-affirmative s10x29)
        (author :full-affirmative s10x28)
        (author :neutral-affirmative s10x19)
        (author :full-affirmative s10x36)
        (author :full-affirmative s10x34)
        (author :neutral-affirmative s10i3)
        (author :full-affirmative s10a2)
        (root :neutral-affirmative s11a2)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x2)
        (author :full-affirmative s11x4)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x5)
        (author :full-affirmative s11x7)
        (author :full-affirmative s11x8)
        (author :full-affirmative s11x6)
        (author :neutral-affirmative s11x5)
        (author :full-negative s12x)
        (author :neutral-affirmative s12x5)
        (root :modal author)
        (author :full-negative s12x)
        (author :full-affirmative s12x20)
        (author :full-affirmative s12x5)
        (author :full-affirmative s12x16)
        (author :full-affirmative s12x14)
        (author :full-affirmative s12i2)
        (author :full-affirmative s12x13)
        (author :partial-affirmative s12x13)))

### Differences between run 1 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: country :possessor government-organization; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 农村; 整治-01 :mod 要; 要; 提及-01 :aspect state; 发布-01 :time date-entity; 发布-01 :purpose 强调-01; 振兴-01 :aspect imperfective; 强调-01 :aspect state
  you have, the gold does not: government-organization :mod country; 强调-01 :ARG0 文件; 振兴-01 :aspect state; 强调-01 :aspect performance; 提及-01 :ARG0 文件; 提及-01 :mod 其中; 其中; 提及-01 :ARG1 整治-01; 彩礼 :place 农村; 提及-01 :aspect performance; 发布-01 :temporal date-entity
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: and; and :op1 发布-01; and :op2 禁止-01; 禁止-01 :place s2d; s2d; 禁止-01 :aspect state; and :op3 要求-01; 要求-01; 要求-01 :ARG1 摒弃-01; 要求-01 :place s2d; s2d; 要求-01 :aspect performance; and :temporal 此前
  you have, the gold does not: 禁止-01 :ARG0 文件; 禁止-01 :aspect performance; 要求-03 :ARG0 文件; 要求-03; 要求-03 :ARG1 摒弃-01; 要求-03 :aspect performance; 发布-01 :temporal 此前; 发布-01 :mod 也; 也
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: 带-01; 带-01 :ARG0 记者; have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 彩礼 :mod country; 了解-01 :aspect process; 带-01 :ARG2 person; person :name name; name; name :op1 "您"; person :refer-person "2nd" ... (5 more)
  you have, the gold does not: 带-03; 带-03 :ARG0 记者; have-org-role-91 :ARG3 记者; have-org-role-91; have-org-role-91 :ARG2 newspaper; name :op2 "新闻"; 带-03 :ARG1 person; person :refer-person 2nd; person :refer-number singular; 带-03 :ARG2 了解-01; 了解-01 :ARG0 person; 彩礼 :place country; 了解-01 :aspect performance; 带-03 :place 专题 ... (2 more)
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 习俗; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间; 民间 :mod country; name; and :op2 给予-01; 给予-01 :ARG1 新娘; 给予-01 :ARG2 and ... (7 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 民间; 民间 :place country; exist-91 :ARG2 习俗; identity-91 :ARG1 习俗; identity-91; identity-91 :ARG2 给予-01; 给予-01 :ARG2 新娘; 给予-01 :ARG1 and; 给予-01 :temporal 结婚-01; 结婚-01 :ARG0 and; and; and :op1 男 ... (11 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 交还-01 :temporal 婚后; 婚后; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; 购置-01 :aspect habitual
  you have, the gold does not: 交还-01 :ARG2 人; 人; 人 :quant 2; 人 :mod 夫妻; 交还-01 :mod 通常; 通常; 交还-01 :temporal 后; 后; 后 :op1 结婚-01; 结婚-01; 结婚-01 :aspect performance; 用于-01 :ARG1 彩礼; 用于-01 :ARG2 购置-01; 购置-01 :ARG1 and ... (2 more)
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 一样-01 :ARG1 彩礼; 一样-01 :manner 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 决定-01 :aspect performance; 男方 :possessor 条件; 视-01 :aspect habitual; and-91 :op3 出现-01; 出现-01 :place 地区; 地区 :mod country ... (2 more)
  you have, the gold does not: and; and :op1 一样-01; 一样-01 :polarity -; 一样-01 :ARG0 彩礼; 一样-01 :mod 通常; 一样-01 :aspect state; and :op2 决定-01; 前 :op1 结婚-01; 结婚-01; 结婚-01 :aspect performance; 条件 :possessor 男方; 视-01 :aspect performance; 决定-01 :aspect habitual; and :op3 出现-01 ... (6 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01; 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 来; 来 :op1 近年; 近年; 出现-01 :place country; 均匀-01 :ARG1 比例; 导致-01 :effect 困难-01; 困难-01 :ARG1 结婚 ... (11 more)
  you have, the gold does not: but-91; but-91 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 困难-01; 困难-01 :ARG0 结婚-01; 结婚-01; 结婚-01 :place country; 结婚-01 :aspect performance; 困难-01 :mod 极为; 极为; 困难-01 :aspect state; have-cause-91 :ARG2 and; 出现-01 :ARG0 country; 现象 :mod 萎缩-01 ... (7 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: and :op1 促使-01; 促使-01; 促使-01 :ARG0 情况; 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; 促使-01 :aspect performance; monetary-quantity :unit 万元; 万元; monetary-quantity :quant 14; monetary-quantity :mod 惊人; 惊人; 达到-01 :theme 彩礼; 彩礼 :possessor 地区; 地区 :mod 部分 ... (24 more)
  you have, the gold does not: and :op1 have-cause-91; have-cause-91; have-cause-91 :ARG1 飙升-01; 费用 :mod 彩礼; 飙升-01 :aspect performance; have-cause-91 :ARG2 情况; 达到-01 :ARG0 彩礼; 彩礼 :place 地区; 地区 :quant 部分; monetary-quantity :quant 140000; monetary-quantity :unit 元; 元; 惊人-01 :ARG0 monetary-quantity; 惊人-01 ... (39 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and; and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; and :op2 治理-02; 治理-02 :time 进入-01; 进入-01 :op1 后; 进入-01 :year 2000; 治理-02 :aspect activity; and :op3 发布-01; 发布-01 :ARG1 literature ... (10 more)
  you have, the gold does not: consecutive; consecutive :op1 视-02; 视-02; 视-02 :ARG0 government-organization; 视-02 :ARG1 彩礼; 视-02 :ARG2 陋习; 视-02 :aspect state; consecutive :op2 治理-02; 治理-02 :ARG0 government-organization; 治理-02 :ARG1 彩礼; 开始-01 :ARG1 治理-02; 开始-01; 治理-02 :mod 便; 便 ... (24 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: 体系 :mod 领导-01; 体系 :mod 治理; 治理; 治理 :ARG1 乡村; 治理 :aspect process; 健全-01 :aspect process; 加强-01 :ARG1 建设-01; 建设-01; 建设-01 :mod 文明; 建设-01 :place 农村; 加强-01 :aspect process; and :op3 and; and :op1 带头-01; 带头-01 :ARG1 示范 ... (40 more)
  you have, the gold does not: 体系 :mod 治理-01; 治理-01 :ARG1 乡村; 领导-01 :ARG1 体系; 健全-01 :aspect performance; 加强-01 :ARG1 建设; 建设; 建设 :mod 文明; 建设 :place 农村; 加强-01 :aspect performance; and :op3 带头-01; 带头-01 :ARG1 示范-01; 示范-01; 示范-01 :ARG0 and; 示范-01 :aspect performance ... (34 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 举行-01 :ARG0 政府; and :op3 禁止-01; 禁止-01 :ARG0 政府; 收取-01 :ARG0 person; person; person :mod 女方; 禁止-01 :aspect state; and :temporal 此前; and :op2 举办-01 ... (10 more)
  you have, the gold does not: 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 有; 有; 禁止-01 :ARG0 文件; 收取-01 :ARG0 女方; 禁止-01 :aspect performance; 发布-01 :temporal 此前; 发布-01 :mod 也; 也 ... (13 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: but-91 :ARG1 得到-01; 举措 :mod 这; 这; 举措 :quant 1; 得到-01 :ARG1 肯定; 肯定; but-91 :ARG2 and; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这 ... (12 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 得到-01; 举措 :mod 这一; 这一; 得到-01 :ARG1 肯定-01; 肯定-01; 肯定-01 :aspect state; 得到-01 :mod 并; 并; and :op2 回复-03; 回复-03; 回复-03 :ARG0 网民; 回复-03 :place 下方; 下方 :op1 留言 ... (14 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发布-01(s1)); (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (发布-01(s1) :after 振兴-01(s1)); (发布-01(s1) :after 整治-01(s1)); (author :full-affirmative 振兴-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (发布-01(s2) :overlap 要求-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 要求-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative have-91(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)); (婚后(s5) :contained 交还-01(s5)); (author :partial-affirmative 交还-01(s5)); (author :partial-affirmative 购置-01(s5)) ... (67 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 发布-01(s1)); (发布-01(s1) :overlap 强调-01(s1)); (author :full-affirmative 要求-03(s2)); (彩礼(s1) :same-entity 彩礼(s2)); (document-creation-time :overlap 带-03(s3)); (带-03(s3) :overlap 了解-01(s3)); (author :full-affirmative 带-03(s3)); (彩礼(s2) :same-entity 彩礼(s3)); (document-creation-time :overlap exist-91(s4)); (exist-91(s4) :overlap 称为-01(s4)); (exist-91(s4) :overlap 给予-01(s4)); (给予-01(s4) :after 结婚-01(s4)); (author :full-affirmative exist-91(s4)); (author :full-affirmative 结婚-01(s4)); (彩礼(s3) :same-entity 彩礼(s4)); (习俗(s2) :same-entity 习俗(s4)); (document-creation-time :overlap 交还-01(s5)); (交还-01(s5) :after 结婚-01(s5)); (author :full-affirmative 结婚-01(s5)); (author :full-affirmative 用于-01(s5)); (彩礼(s4) :same-entity 彩礼(s5)); (document-creation-time :overlap 一样-01(s6)); (一样-01(s6) :overlap 决定-01(s6)); (决定-01(s6) :after 结婚-01(s6)); (一样-01(s6) :overlap 出现-01(s6)); (author :full-affirmative 结婚-01(s6)); (彩礼(s5) :same-entity 彩礼(s6)) ... (37 more)

### Differences between run 2 and the gold

Sentence 1 (2023年 2月 ， 中国 政府 发布 2023年 中央 一号 文件 强调 乡村 振兴 任务 ， 其中 提及 要 整治 农村 “ 天价 彩礼 ” 问题 。)
  the gold has, you do not: country :possessor government-organization; 文件 :mod date-entity; 提及-01 :ARG1 文件; 整治-01 :ARG2 提及-01; 问题 :mod 农村; 问题 :mod 彩礼; 整治-01 :mod 要; 要; 提及-01 :aspect state; 发布-01 :time date-entity; 发布-01 :purpose 强调-01; 振兴-01 :aspect imperfective; 强调-01 :aspect state
  you have, the gold does not: government-organization :mod country; 文件 :temporal date-entity; 强调-01 :ARG0 文件; 振兴-01 :aspect process; 强调-01 :aspect performance; 提及-01 :ARG0 文件; 提及-01 :ARG1 整治-01; 问题 :topic 彩礼; 问题 :place 农村; 提及-01 :mod 其中; 其中; 提及-01 :aspect performance; 发布-01 :temporal date-entity
Sentence 2 (此前 也 有 部分 地方 政府 发布 文件 ， 禁止 收取 天价 彩礼 ， 要求 摒弃 这种 “ 落后 的 习俗 ” 。)
  the gold has, you do not: and; and :op1 发布-01; 发布-01 :ARG0 government-organization; government-organization; government-organization :name name; name; name :op1 "政府"; government-organization :mod 地方; government-organization :quant 部分; and :op2 禁止-01; 收取-01 :aspect performance; 禁止-01 :place s2d; s2d; 禁止-01 :aspect state ... (8 more)
  you have, the gold does not: 发布-01 :ARG0 政府; 政府; 政府 :mod 地方; 政府 :quant 部分; 禁止-01 :ARG0 文件; 收取-01 :aspect habitual; 禁止-01 :aspect habitual; 要求-02 :ARG0 文件; 要求-02; 要求-02 :ARG2 摒弃-01; 摒弃-01 :aspect habitual; 要求-02 :aspect habitual; 发布-01 :temporal 此前; 发布-01 :mod 也 ... (1 more)
Sentence 3 (本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。)
  the gold has, you do not: have-rel-role-91 :ARG1 记者; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; 带-01 :ARG1 了解-01; 了解-01 :ARG0 记者; 彩礼 :mod country; 带-01 :ARG2 person; person :name name; name; name :op1 "您"; person :refer-person "2nd"; 带-01 :mod 将; 将; 带-01 :topic 专题 ... (2 more)
  you have, the gold does not: have-org-role-91 :ARG3 记者; have-org-role-91; have-org-role-91 :ARG2 newspaper; name :op2 "新闻"; 带-01 :ARG1 person; person :refer-person 2nd; person :refer-number singular; 带-01 :ARG2 了解-01; 了解-01 :ARG0 person; 彩礼 :place country; 带-01 :place 专题; 专题 :mod 本期; 带-01 :aspect performance
Sentence 4 (在 中国 民间 有 一种 习俗 ， 当 男女 结婚 时 ， 新郎 将 给予 新娘 一部分 财产 或 首饰 ， 以 作为 结婚 聘礼 ， 这种 习俗 被 称为 “)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 习俗; 称为-01 :ARG2 name; name :ARG2 彩礼; 称为-01 :aspect habitual; 称为-01 :mode imperative; have-91 :aspect habitual; have-91 :place 民间; 民间 :mod country; name; 给予-01 :ARG1 新娘; 给予-01 :ARG2 and; and ... (6 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 民间; 民间 :place country; exist-91 :ARG2 习俗; exist-91 :aspect state; 给予-01 :ARG2 新娘; 给予-01 :ARG1 or; or; or :op1 财产; or :op2 首饰; 给予-01 :temporal 结婚-01; 结婚-01 :aspect habitual; 给予-01 :purpose 作为-01 ... (9 more)
Sentence 5 (彩礼 通常 在 婚后 交还 给 夫妻 二 人 ， 以 用于 购置 家具 或 生活 用品 。)
  the gold has, you do not: 交还-01 :ARG2 person; person; person :name name; name; name :op1 "人"; person :quant 2; person :mod 夫妻; 交还-01 :temporal 婚后; 婚后; 购置-01 :ARG1 用于-01; and :ARG1 购置-01; and; and :op1 家具; and :op2 用品
  you have, the gold does not: 交还-01 :ARG2 人; 人; 人 :quant 2; identity-91 :ARG1 人; identity-91; identity-91 :ARG2 夫妻; 交还-01 :frequency 通常; 通常; 交还-01 :temporal 后; 后; 后 :op1 婚; 婚; 用于-01 :ARG1 彩礼; 用于-01 :ARG2 购置-01 ... (5 more)
Sentence 6 (不同 地区 的 彩礼 通常 不 一样 ， 女方 在 结婚 前 也 会 视 男方 条件 决定 金额 ， 这种 习俗 在 中国 大部分 地区 均 有 出现 。)
  the gold has, you do not: and-91; and-91 :op1 一样-01; 一样-01 :ARG1 彩礼; 彩礼 :place 地区; 一样-01 :manner 通常; 一样-01 :aspect habitual; and-91 :op2 决定-01; 前 :op1 结婚; 结婚; 决定-01 :aspect performance; 男方 :possessor 条件; and-91 :op3 出现-01; 出现-01 :place 地区; 地区 :mod country ... (2 more)
  you have, the gold does not: and; and :op1 一样-01; 一样-01 :polarity -; 一样-01 :ARG0 彩礼; 彩礼 :possessor 地区; 一样-01 :frequency 通常; 一样-01 :aspect state; and :op2 决定-01; 条件 :possessor 男方; 前 :op1 结婚-01; 结婚-01; 结婚-01 :aspect habitual; 决定-01 :aspect habitual; and :op3 出现-01 ... (6 more)
Sentence 7 (但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。)
  the gold has, you do not: 导致-01; 导致-01 :cause and; 现象 :mod 萎缩; 萎缩; 萎缩 :ARG0 人口; 萎缩 :aspect performance; 出现-01 :temporal 来; 出现-01 :place country; 出现-01 :aspect performance; 导致-01 :effect 困难-01; 困难-01 :ARG1 结婚; 结婚; 结婚 :place country; have-degree-91 :ARG2 困难-01 ... (4 more)
  you have, the gold does not: but-91; but-91 :ARG1 have-cause-91; have-cause-91; have-cause-91 :ARG1 困难-01; 困难-01 :ARG0 结婚-01; 结婚-01; 结婚-01 :place country; 结婚-01 :aspect process; 困难-01 :degree intensifier; 困难-01 :aspect state; have-cause-91 :ARG2 and; 出现-01 :ARG0 country; 现象 :mod 萎缩-01; 萎缩-01 ... (5 more)
Sentence 8 (这些 情况 促使 彩礼 费用 飙升 ， 部分 地区 的 平均 彩礼 达到 了 惊人 的 14 万元 ， 甚至 有 出现 女方 家属 要求 男方 给予 至少 50)
  the gold has, you do not: 促使-01 :ARG1 飙升-01; 费用 :possessor 彩礼; monetary-quantity :unit 万元; 万元; monetary-quantity :quant 14; 达到-01 :theme 彩礼; 彩礼 :possessor 地区; 地区 :mod 部分; 出现-01 :ARG0 地区; 出现-01 :ARG1 要求-01; 要求-01; 要求-01 :ARG0 家属; 要求-01 :ARG1 男方; 要求-01 :ARG2 给予-01 ... (15 more)
  you have, the gold does not: 促使-01 :ARG1 费用; 费用 :mod 彩礼; 促使-01 :ARG2 飙升-01; 飙升-01 :aspect process; 达到-01 :ARG0 彩礼; 彩礼 :place 地区; 地区 :quant 部分; monetary-quantity :quant 140000; monetary-quantity :unit 元; 元; 出现-01 :ARG1 情况; identity-91 :ARG1 情况; identity-91; identity-91 :ARG2 and ... (29 more)
Sentence 9 (中国 政府 视 彩礼 为 “ 陋习 ” ， 自 进入 2000 年 后 便 开始 逐步 治理 ， 2023 年 2 月 ， 中国 政府 发布 2023 年 中央)
  the gold has, you do not: and; and :op1 视-01; 视-01; 视-01 :ARG0 government-organization; 视-01 :ARG1 彩礼; 视-01 :ARG2 陋习; 视-01 :aspect state; and :op2 治理-02; 治理-02 :time 进入-01; 进入-01 :op1 后; 进入-01 :year 2000; 治理-02 :aspect activity; and :op3 发布-01; 发布-01 :ARG1 literature ... (11 more)
  you have, the gold does not: consecutive; consecutive :op1 视-02; 视-02; 视-02 :ARG0 government-organization; 视-02 :ARG1 彩礼; 视-02 :ARG2 陋习; 视-02 :aspect state; consecutive :op2 治理-02; 治理-02 :ARG0 government-organization; 治理-02 :ARG1 彩礼; 治理-02 :temporal 后; 后 :op1 进入-01; 进入-01 :ARG1 date-entity; date-entity :year 2000 ... (25 more)
Sentence 10 (“ 八 、 健全 党组织 领导 的 乡村 治理 体系 （ 三十 ） 加强 农村 精神 文明 建设 …… 党员 、 干部 带头 示范 ， 扎实 开展 高价 彩礼 )
  the gold has, you do not: 体系 :mod 领导-01; 体系 :mod 治理; 治理; 治理 :ARG1 乡村; 治理 :aspect process; 健全-01 :aspect process; 加强-01 :ARG1 建设-01; 建设-01; 建设-01 :mod 文明; 建设-01 :place 农村; 加强-01 :aspect process; and :op3 and; and :op1 带头-01; 带头-01 ... (39 more)
  you have, the gold does not: 体系 :topic 治理-01; 治理-01 :ARG1 乡村; 领导-01 :ARG1 体系; 健全-01 :aspect performance; 加强-01 :ARG1 建设; 建设; 建设 :mod 文明; 建设 :topic 农村; 加强-01 :aspect performance; and :op3 示范-01; 示范-01; 示范-01 :ARG0 and; 示范-01 :manner 带头; 带头 ... (31 more)
Sentence 11 (此前 也 有 地方 政府 发布 文件 、 举行 相关 活动 ， 禁止 女方 收取 天价 彩礼 ， 并 在 体育馆 举办 集体 婚礼 ， 要求 女方 签署 公开 )
  the gold has, you do not: and :op1 and; and; 收取-01 :ARG0 person; person; person :mod 女方; 收取-01 :aspect performance; 禁止-01 :aspect state; and :temporal 此前; and :op2 举办-01; and :op3 要求-01; 要求-01; 要求-01 :ARG0 政府; 要求-01 :ARG1 签署-01; 签署-01 :ARG0 person ... (6 more)
  you have, the gold does not: 发布-01 :temporal 此前; 发布-01 :mod 也; 也; 收取-01 :ARG0 女方; 收取-01 :aspect habitual; 禁止-01 :aspect habitual; and :op4 举办-01; 举办-01 :mod 并; 并; and :op5 要求-02; 要求-02; 要求-02 :ARG1 女方; 要求-02 :ARG2 签署-01; 签署-01 :ARG0 女方 ... (4 more)
Sentence 12 (但 这 一 举措 并 没有 得到 肯定 ， 大部分 网民 在 相关 留言 下方 回复 ， 认为 这 一 举措 系 本末倒置 ， 应当 先 管理 在 民众 中 存)
  the gold has, you do not: but-91 :ARG1 得到-01; 得到-01 :ARG1 肯定; 肯定; 得到-01 :aspect performance; but-91 :ARG2 and; and :op1 回复-01; 回复-01; 回复-01 :ARG0 网民; 回复-01 :ARG1 举措; 举措; 举措 :mod 这; 这; 举措 :quant 1; 本末倒置 :ARG0 举措 ... (10 more)
  you have, the gold does not: but-91 :ARG1 and; and :op1 得到-01; 得到-01 :ARG1 肯定-01; 肯定-01; 肯定-01 :aspect state; 得到-01 :mod 并; 并; 得到-01 :aspect state; and :op2 回复-03; 回复-03; 回复-03 :ARG0 网民; 回复-03 :place 下方; 下方 :op1 留言; 回复-03 :aspect performance ... (12 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发布-01(s1)); (发布-01(s1) :contained 强调-01(s1)); (发布-01(s1) :contained date-entity(s1)); (发布-01(s1) :after 要(s1)); (提及-01(s1) :overlap 整治-01(s1)); (发布-01(s1) :after 振兴-01(s1)); (发布-01(s1) :after 整治-01(s1)); (author :full-affirmative 振兴-01(s1)); (author :full-affirmative 发布-01(s1)); (author :full-affirmative 整治-01(s1)); (发布-01(s2) :after 禁止-01(s2)); (禁止-01(s2) :overlap 要求-01(s2)); (document-creation-time :before 发布-01(s2)); (要求-01(s2) :overlap 摒弃-01(s2)); (禁止-01(s2) :after 收取-01(s2)); (发布-01(s2) :overlap 要求-01(s2)); (author :full-affirmative 发布-01(s2)); (author :full-affirmative 要求-01(s2)); (author :full-affirmative 要求-01(s2)); (document-creation-time :after 了解-01(s3)); (带-01(s3) :overlap 了解-01(s3)); (author :partial-affirmative 了解-01(s3)); (结婚-01(s4) :contained 给予-01(s4)); (author :full-affirmative have-91(s4)); (author :neutral-affirmative 男女(s4)); (交还-01(s5) :after 购置-01(s5)); (婚后(s5) :contained 交还-01(s5)); (author :partial-affirmative 交还-01(s5)) ... (70 more)
  you have, the gold does not: (document-creation-time :before date-entity(s1)); (date-entity(s1) :overlap 发布-01(s1)); (document-creation-time :before date-entity(s1)); (发布-01(s1) :overlap 强调-01(s1)); (发布-01(s1) :after 发布-01(s2)); (author :full-affirmative 要求-02(s2)); (彩礼(s1) :same-entity 彩礼(s2)); (document-creation-time :after 带-01(s3)); (彩礼(s2) :same-entity 彩礼(s3)); (document-creation-time :overlap exist-91(s4)); (document-creation-time :overlap 给予-01(s4)); (author :full-affirmative exist-91(s4)); (author :full-affirmative 结婚-01(s4)); (author :full-affirmative 作为-01(s4)); (彩礼(s3) :same-entity 彩礼(s4)); (习俗(s2) :same-entity 习俗(s4)); (document-creation-time :overlap 交还-01(s5)); (author :full-affirmative 用于-01(s5)); (彩礼(s4) :same-entity 彩礼(s5)); (document-creation-time :overlap 一样-01(s6)); (author :full-affirmative 结婚-01(s6)); (彩礼(s5) :same-entity 彩礼(s6)); (习俗(s4) :same-entity 习俗(s6)); (document-creation-time :overlap have-cause-91(s7)); (author :full-affirmative have-cause-91(s7)); (document-creation-time :overlap 促使-01(s8)); (author :full-affirmative 出现-01(s8)); (author :full-affirmative 要求-02(s8)) ... (22 more)

## Practice document 4 (zh-t0012)

The document, one sentence per line: the sentence number, a tab, its words.

1	香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 直言 重考 DSE 对 其 压力 很 大 ， 但 其 考入 香港 中文 大学 的 目标 随着 时间 的 推移 只会 愈发 坚定 。
2	阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一个 他 并 不 感兴趣 的 专业 ， 他 对此 感到 十分 痛苦 ， 最后 在 入学 一个 月 后 下定 决心 退学 重考 DSE 。
3	阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ， 他 重新 加入 了 DSE 考生 的 队伍 。
4	提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ， 但 一些 中学 时代 的 老师 听闻 此事 时 感到 错愕 和 不解 ， 对此 阿耀 表示 ： “ 人生 这场 游戏 要 有 大起大落 才 好玩 。”
5	在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊 的 情况 下 仍然 坚持 温书 ， 并 于 元旦 前 康复 。
6	同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。
7	到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE 分卷 、 2012 至 2022 年 的 所有 英文 DSE 分卷 ， 还 做 了 大量 的 模拟 试题 。
8	阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 的 小宇宙 。”

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1k / 开考-00
        :ARG1 (s1x / event
            :name (s1n / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试"))
        :temporal (s1d / 今日)
        :temporal (s1t / date-entity :month 4 :day 21)
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / newspaper
            :name (s1n2 / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1c / 考生
            :quant 1
            :unit (s1u / 位)
            :mod (s1m / 维基人)
            :ARG0-of (s1p / 参加-01
                :ARG1 s1x
                :mod (s1m2 / 二度)
                :aspect performance))
        :aspect performance)
    :op3 (s1z / 直言-01
        :ARG0 s1c
        :ARG1 (s1b / but-91
            :ARG1 (s1h / have-mod-91
                :ARG1 (s1y / 压力
                    :possessor s1c
                    :topic (s1r / 重考-00
                        :ARG0 s1c
                        :ARG1 s1x
                        :aspect performance))
                :ARG2 (s1g / 大
                    :degree intensifier)
                :aspect state)
            :ARG2 (s1j / 坚定-01
                :ARG1 (s1o / 目标
                    :possessor s1c
                    :ARG1-of (s1i / identity-91
                        :ARG2 (s1q / 考入-01
                            :ARG0 s1c
                            :ARG1 (s1s / school
                                :name (s1n3 / name :op1 "香港" :op2 "中文" :op3 "大学"))
                            :aspect performance)))
                :mod (s1m3 / 只)
                :mod (s1m4 / 愈发)
                :temporal (s1e / 随着
                    :op1 (s1f / 推移-00
                        :ARG1 (s1ti / 时间)
                        :aspect process))
                :aspect process))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2a / individual-person
        :name (s2n / name :op1 "阿耀")
        :mod (s2m / 化名))
    :ARG2 (s2w / newspaper
        :name (s2n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2c / consecutive
        :op1 (s2f / 发挥-01
            :ARG0 s2a
            :manner (s2m2 / 失常)
            :topic (s2k / 科
                :quant 1)
            :place (s2d / event
                :name (s2n3 / name :op1 "DSE"))
            :temporal (s2q / 去年)
            :aspect performance)
        :op2 (s2r / 入读-01
            :polarity -
            :ARG0 s2a
            :ARG1 (s2u / school
                :name (s2n4 / name :op1 "中大")
                :ARG1-of (s2x / 希望-01
                    :ARG0 s2a
                    :aspect state))
            :aspect performance)
        :op3 (s2r2 / 入读-01
            :ARG0 s2a
            :ARG1 (s2z / 专业
                :quant 1
                :unit (s2u2 / 个)
                :part-of (s2s / school
                    :name (s2n5 / name :op1 "城大"))
                :ARG1-of (s2y / 感兴趣-01
                    :polarity -
                    :ARG0 s2a
                    :aspect state))
            :mod (s2m3 / 只能)
            :aspect performance)
        :op4 (s2g / 感到-01
            :ARG0 s2a
            :ARG1 (s2p / 痛苦-01
                :ARG0 s2a
                :degree intensifier
                :aspect state)
            :reason (s2t / thing :refer-person 3rd :refer-number singular)
            :aspect state)
        :op5 (s2e / 下定-01
            :ARG0 s2a
            :ARG1 (s2j / 决心
                :topic (s2h / consecutive
                    :op1 (s2i / 退学-01
                        :ARG0 s2a
                        :aspect performance)
                    :op2 (s2o / 重考-00
                        :ARG0 s2a
                        :ARG1 s2d
                        :aspect performance)))
            :temporal (s2l / 最后)
            :temporal (s2ti / temporal-quantity
                :quant 1
                :unit (s2u3 / 个月)
                :mod (s2af / 后
                    :op1 (s2ru / 入学-00
                        :ARG0 s2a)))
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3z / 直言-01
    :ARG0 (s3a / individual-person
        :name (s3n / name :op1 "阿耀"))
    :ARG1 (s3c / consecutive
        :op1 (s3b / but-91
            :ARG1 (s3i / identity-91
                :ARG1 (s3t / thing :refer-person 3rd :refer-number singular)
                :ARG2 (s3d / 决定
                    :quant 1
                    :unit (s3u / 个)
                    :ARG0-of (s3p / 痛苦-01
                        :aspect state))
                :aspect state)
            :ARG2 (s3r / 让-02
                :ARG0 (s3e / 读-01
                    :ARG0 s3a
                    :ARG1 (s3m / 专业
                        :ARG1-of (s3l / 喜欢-01
                            :polarity -
                            :ARG0 s3a
                            :aspect state))
                    :place (s3s / 学校
                        :ARG1-of (s3l2 / 喜欢-01
                            :polarity -
                            :ARG0 s3a
                            :aspect state))
                    :aspect habitual)
                :ARG1 s3a
                :ARG2 (s3p2 / 痛苦-01
                    :ARG0 s3a
                    :aspect state)
                :mod (s3g / 更)
                :aspect state))
        :op2 (s3j / 加入-01
            :ARG0 s3a
            :ARG1 (s3q / 队伍
                :possessor (s3k / 考生
                    :mod (s3dse / DSE)))
            :mod (s3x / 重新)
            :temporal (s3o / date-entity
                :month 10
                :mod (s3f / 退-01
                    :polarity -
                    :ARG1 (s3h / 暑气)
                    :aspect state))
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4z / and
    :op1 (s4b / 表示-01
        :ARG0 (s4a / individual-person
            :name (s4n / name :op1 "阿耀"))
        :temporal (s4t / 提到-01
            :ARG0 (s4i / implicit-argument)
            :ARG1 (s4r / 原因
                :topic (s4k / 坚持-01
                    :ARG0 s4a
                    :aspect state))
            :aspect performance)
        :ARG1 (s4c / but-91
            :ARG1 (s4g / 给-01
                :ARG0 (s4p / 人
                    :quant (s4q / 许多)
                    :ARG1-of (s4y / identity-91
                        :ARG2 (s4o / or
                            :op1 (s4t2 / 同学
                                :place (s4s / school
                                    :name (s4n2 / name :op1 "城大")))
                            :op2 (s4f / 朋友
                                :place (s4s2 / school
                                    :name (s4n3 / name :op1 "中大"))))))
                :ARG1 (s4e / and
                    :op1 (s4j / 鼓励-01
                        :ARG0 s4p
                        :ARG1 s4a
                        :mod (s4m / 莫大)
                        :aspect performance)
                    :op2 (s4j2 / 支持-00
                        :ARG0 s4p
                        :ARG1 s4a
                        :aspect performance))
                :ARG2 s4a
                :mod (s4d / 都)
                :aspect performance)
            :ARG2 (s4h / and
                :op1 (s4w / 错愕-01
                    :ARG0 (s4l / 老师
                        :quant (s4q2 / 一些)
                        :mod (s4v / 时代
                            :mod (s4zz / 中学)))
                    :temporal (s4x / 听闻-01
                        :ARG0 s4l
                        :ARG1 (s4u / 此事)
                        :aspect performance)
                    :aspect state)
                :op2 (s4w2 / 不解-01
                    :ARG0 s4l
                    :aspect state)))
        :aspect performance)
    :op2 (s4b2 / 表示-01
        :ARG0 s4a
        :ARG1 (s4cn / have-condition-91
            :ARG1 (s4hw / 好玩-01
                :ARG0 (s4gm / 游戏
                    :topic (s4rs / 人生)
                    :mod (s4zc / 这场))
                :aspect state)
            :ARG2 (s4yo / 有-03
                :ARG0 s4gm
                :ARG1 (s4dd / 大起大落)
                :aspect state))
        :aspect performance))

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5r / 染疫-00
        :ARG0 (s5a / individual-person
            :name (s5n / name :op1 "阿耀"))
        :cause (s5z / 震荡-00
            :ARG0 (s5y / 疫情
                :mod (s5d / disease
                    :name (s5n2 / name :op1 "COVID-19")))
            :mod (s5f / 反复)
            :aspect process)
        :temporal (s5b / 底
            :part-of (s5t / date-entity :year 2022))
        :aspect performance)
    :op2 (s5e / 渡过-01
        :ARG0 s5a
        :ARG1 (s5g / festival
            :name (s5n3 / name :op1 "圣诞"))
        :place (s5h / facility
            :name (s5n4 / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :mod (s5i / 不得不)
        :aspect performance)
    :op3 (s5j / 坚持-01
        :ARG0 s5a
        :ARG1 (s5k / 温书-01
            :ARG0 s5a
            :aspect activity)
        :mod (s5l / 仍然)
        :condition (s5m / exist-91
            :ARG2 (s5p / 胶囊
                :mod (s5q / 连花清瘟))
            :mod (s5o / 只)
            :aspect state)
        :aspect activity)
    :op4 (s5s / 康复-01
        :ARG0 s5a
        :mod (s5u / 并)
        :temporal (s5v / 前
            :op1 (s5w / festival
                :name (s5n5 / name :op1 "元旦")))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6c / and
    :op1 (s6l / 落下-03
        :polarity -
        :ARG0 (s6p / person :refer-person 3rd :refer-number singular
            :ARG0-of (s6w / 作为-02
                :ARG1 (s6e / 编者
                    :mod (s6k / organization
                        :name (s6n / name :op1 "维基百科")))
                :aspect state))
        :ARG1 (s6g / 工作
            :place (s6k2 / organization
                :name (s6n2 / name :op1 "维基百科")))
        :mod (s6y / 也)
        :mod (s6o / 一点)
        :purpose (s6h / 缓解-01
            :ARG0 s6p
            :ARG1 (s6r / 压力)
            :aspect process)
        :temporal (s6t / 同时)
        :aspect habitual)
    :op2 (s6f / 完成-01
        :ARG0 s6p
        :ARG1 (s6j / 计划
            :possessor s6p
            :mod (s6m / 目标)
            :topic (s6z / 专题
                :mod (s6u / country
                    :name (s6n3 / name :op1 "美国"))))
        :mod (s6s / 成功)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7c / and
    :op1 (s7f / 完成-01
        :ARG0 (s7a / individual-person
            :name (s7n / name :op1 "阿耀"))
        :ARG1 (s7e / and
            :op1 (s7p / 分卷
                :mod (s7m / 数学)
                :mod (s7d / DSE)
                :quant (s7q / 所有)
                :temporal (s7b / between
                    :op1 (s7t / date-entity :year 1980)
                    :op2 (s7t2 / date-entity :year 2022)))
            :op2 (s7p2 / 分卷
                :mod (s7m2 / 化学)
                :mod (s7d2 / DSE)
                :quant (s7q2 / 所有)
                :temporal (s7b2 / between
                    :op1 (s7t3 / date-entity :year 1984)
                    :op2 (s7t4 / date-entity :year 2022)))
            :op3 (s7p3 / 分卷
                :mod (s7m3 / 英文)
                :mod (s7d3 / DSE)
                :quant (s7q3 / 所有)
                :temporal (s7b3 / between
                    :op1 (s7t5 / date-entity :year 2012)
                    :op2 (s7t6 / date-entity :year 2022))))
        :mod (s7y / 已经)
        :temporal (s7o / 初
            :part-of (s7t7 / date-entity :month 4))
        :aspect performance)
    :op2 (s7z / 做-01
        :ARG0 s7a
        :ARG1 (s7s / 试题
            :mod (s7g / 模拟)
            :quant (s7l / 大量))
        :mod (s7h / 还)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8a / individual-person
        :name (s8n / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper
        :name (s8n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8i / identity-91
        :polarity -
        :ARG1 (s8y / 压力)
        :ARG2 (s8s / 事
            :quant 1
            :unit (s8u / 件)
            :mod (s8k / 坏))
        :frequency (s8f / 有时)
        :cause (s8t / 推动-01
            :ARG0 (s8y2 / 压力
                :mod (s8o / 只有))
            :ARG1 (s8p / 人
                :quant 1
                :unit (s8u2 / 个))
            :ARG2 (s8c / and
                :op1 (s8d / 发挥-01
                    :ARG0 s8p
                    :ARG1 (s8l / 力
                        :possessor s8p
                        :quant (s8q / 所有))
                    :aspect performance)
                :op2 (s8e / 爆发-01
                    :ARG0 s8p
                    :ARG1 (s8x / 小宇宙
                        :possessor s8p)
                    :aspect performance))
            :aspect habitual)
        :aspect state)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1d)
               (s1d :overlap s1t)
               (document-creation-time :overlap s1k)
               (document-creation-time :before s1v)
               (document-creation-time :overlap s1z)
               (s1z :overlap s1h)
               (s1z :overlap s1j)
               (s1v :before s1p)
               (s1h :overlap s1r)
               (document-creation-time :before s2b)
               (s2b :after s2f)
               (s2f :after s2r)
               (s2r :after s2r2)
               (s2r2 :after s2g)
               (s2g :after s2e)
               (s2e :after s2i)
               (s2e :after s2o)
               (s2e :before s2ru)
               (document-creation-time :before s3z)
               (s3z :overlap s3b)
               (s3b :after s3j)
               (document-creation-time :before s4b)
               (s4b :after s4g)
               (s4g :overlap s4w)
               (s4w :after s4x)
               (document-creation-time :before s4b2)
               (document-creation-time :before s5r)
               (s5r :after s5e)
               (s5e :after s5j)
               (s5j :after s5s)
               (s5b :overlap s5r)
               (document-creation-time :before s6l)
               (s6l :overlap s6f)
               (s6l :overlap s6h)
               (document-creation-time :before s7f)
               (s7o :overlap s7f)
               (s7f :overlap s7z)
               (document-creation-time :before s8b)
               (document-creation-time :overlap s8i)
               (s8i :overlap s8t)
               (s8t :overlap s8d)
               (s8t :overlap s8e))
    :modal ((root :modal author)
            (author :full-affirmative s1k)
            (author :full-affirmative s1v)
            (author :full-affirmative s1z)
            (author :full-affirmative s1p)
            (author :full-affirmative s1h)
            (author :full-affirmative s1r)
            (author :full-affirmative s1j)
            (author :neutral-affirmative s1q)
            (author :full-affirmative s2b)
            (author :full-affirmative s2f)
            (author :full-negative s2r)
            (author :full-affirmative s2r2)
            (author :full-affirmative s2x)
            (author :full-negative s2y)
            (author :full-affirmative s2g)
            (author :full-affirmative s2p)
            (author :full-affirmative s2e)
            (s2e :unspecified s2i)
            (s2e :unspecified s2o)
            (author :full-affirmative s3z)
            (author :full-affirmative s3i)
            (author :full-affirmative s3p)
            (author :full-affirmative s3r)
            (author :full-affirmative s3e)
            (author :full-negative s3l)
            (author :full-negative s3l2)
            (author :full-affirmative s3p2)
            (author :full-affirmative s3j)
            (author :full-negative s3f)
            (author :full-affirmative s4b)
            (author :full-affirmative s4t)
            (author :full-affirmative s4k)
            (author :full-affirmative s4g)
            (author :full-affirmative s4j)
            (author :full-affirmative s4j2)
            (author :full-affirmative s4w)
            (author :full-affirmative s4w2)
            (author :full-affirmative s4x)
            (author :full-affirmative s4b2)
            (author :full-affirmative s4hw)
            (author :full-affirmative s4yo)
            (author :full-affirmative s5r)
            (author :full-affirmative s5z)
            (author :full-affirmative s5e)
            (author :full-affirmative s5j)
            (author :full-affirmative s5k)
            (author :full-affirmative s5m)
            (author :full-affirmative s5s)
            (author :full-negative s6l)
            (author :full-affirmative s6h)
            (author :full-affirmative s6w)
            (author :full-affirmative s6f)
            (author :full-affirmative s7f)
            (author :full-affirmative s7z)
            (author :full-affirmative s8b)
            (author :full-negative s8i)
            (author :full-affirmative s8t)
            (author :full-affirmative s8d)
            (author :full-affirmative s8e))
    :coref ((s1c :same-entity s2a)
            (s2a :same-entity s3a)
            (s3a :same-entity s4a)
            (s4a :same-entity s5a)
            (s5a :same-entity s6p)
            (s6p :same-entity s7a)
            (s7a :same-entity s8a)
            (s1w :same-entity s2w)
            (s2w :same-entity s4w)
            (s1x :same-entity s2d)
            (s2d :same-entity s3dse)
            (s2e :same-event s3j)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1k1 / 开考-00
        :ARG1 (s1e / event
            :name (s1n / name :op1 "香港" :op2 "中学" :op3 "文凭" :op4 "考试")
            :ARG1-of (s1i / identity-91
                :ARG2 (s1e2 / event
                    :name (s1n4 / name :op1 "DSE"))))
        :temporal (s1t / 今日)
        :temporal (s1d / date-entity :month 4 :day 21)
        :aspect performance)
    :op2 (s1v / 访问-01
        :ARG0 (s1w / newspaper
            :name (s1n3 / name :op1 "维基" :op2 "新闻"))
        :ARG1 (s1c / 考生
            :quant 1
            :unit (s1u / 位)
            :mod (s1m / 维基人)
            :ARG0-of (s1x / 参加-01
                :ARG1 s1e
                :mod (s1m2 / 二度)
                :aspect performance))
        :aspect performance)
    :op3 (s1z / 直言-01
        :ARG0 s1c
        :ARG1 (s1b / but-91
            :ARG1 (s1h / have-mod-91
                :ARG1 (s1s / 压力
                    :possessor s1c
                    :topic (s1r / 重考-00
                        :ARG0 s1c
                        :ARG1 s1e
                        :aspect performance))
                :ARG2 (s1g / 大
                    :degree intensifier)
                :aspect state)
            :ARG2 (s1j / 坚定-01
                :ARG1 (s1o / 目标
                    :possessor s1c
                    :topic (s1ko / 考入-01
                        :ARG0 s1c
                        :ARG1 (s1un / school
                            :name (s1n5 / name :op1 "香港" :op2 "中文" :op3 "大学"))
                        :aspect performance))
                :temporal (s1sw / 随着
                    :op1 (s1tu / 推移-01
                        :ARG0 (s1ti / 时间)
                        :aspect process))
                :mod (s1mo / 只)
                :mod (s1mo2 / 愈发)
                :aspect state))
        :aspect performance)
    :aspect performance)

# ::snt 2
# sentence level graph:
(s2b / 表示-01
    :ARG0 (s2a / individual-person
        :name (s2n / name :op1 "阿耀")
        :mod (s2h / 化名))
    :ARG2 (s2w / newspaper
        :name (s2n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s2c / consecutive
        :op1 (s2f / 失常-00
            :ARG0 (s2k / 科
                :quant 1
                :part-of (s2e / event
                    :name (s2n3 / name :op1 "DSE")))
            :temporal (s2y / 去年)
            :aspect performance)
        :op2 (s2r / 入读-01
            :polarity -
            :ARG0 s2a
            :ARG1 (s2u / school
                :name (s2n4 / name :op1 "中大")
                :ARG1-of (s2x / 希望-02
                    :ARG0 s2a
                    :aspect state))
            :aspect performance)
        :op3 (s2r2 / 入读-01
            :ARG0 s2a
            :ARG1 (s2z / 专业
                :quant 1
                :unit (s2g / 个)
                :part-of (s2u2 / school
                    :name (s2n5 / name :op1 "城大"))
                :ARG1-of (s2i / 感兴趣-01
                    :polarity -
                    :ARG0 s2a
                    :aspect state))
            :mod (s2m / 只)
            :aspect performance)
        :op4 (s2t / 感到-01
            :ARG0 s2a
            :ARG1 (s2p / 痛苦-01
                :ARG0 s2a
                :degree intensifier
                :aspect state)
            :reason (s2th / thing
                :refer-person 3rd
                :refer-number singular)
            :aspect state)
        :op5 (s2d / 下定-01
            :ARG0 s2a
            :ARG1 (s2de / 决心
                :ARG1-of (s2i2 / identity-91
                    :ARG2 (s2c2 / consecutive
                        :op1 (s2q / 退学-01
                            :ARG0 s2a
                            :aspect performance)
                        :op2 (s2r3 / 重考-00
                            :ARG0 s2a
                            :ARG1 (s2e2 / event
                                :name (s2n6 / name :op1 "DSE"))
                            :aspect performance))))
            :temporal (s2l / 最后)
            :temporal (s2tq / temporal-quantity
                :quant 1
                :unit (s2mu / 月)
                :mod (s2af / 后
                    :op1 (s2ru / 入学-00
                        :ARG0 s2a
                        :aspect performance)))
            :aspect performance))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3z / 直言-01
    :ARG0 (s3a / individual-person
        :name (s3n / name :op1 "阿耀"))
    :ARG1 (s3c / consecutive
        :op1 (s3b / but-91
            :ARG1 (s3i / identity-91
                :ARG1 (s3th / thing
                    :refer-person 3rd
                    :refer-number singular)
                :ARG2 (s3dc / 决定
                    :quant 1
                    :unit (s3u / 个)
                    :ARG0-of (s3p / 痛苦-01
                        :aspect state))
                :aspect state)
            :ARG2 (s3l / 让-02
                :ARG0 (s3r / 读-01
                    :ARG0 s3a
                    :ARG1 (s3m / 专业
                        :ARG1-of (s3x / 喜欢-01
                            :polarity -
                            :ARG0 s3a
                            :aspect state))
                    :place (s3s / 学校
                        :ARG1-of (s3x2 / 喜欢-01
                            :polarity -
                            :ARG0 s3a
                            :aspect state))
                    :aspect activity)
                :ARG1 s3a
                :ARG2 (s3p2 / 痛苦-01
                    :ARG0 s3a
                    :aspect state)
                :mod (s3g / 更)
                :aspect state))
        :op2 (s3j / 加入-01
            :ARG0 s3a
            :ARG1 (s3q / 队伍
                :part-of (s3k / 考生
                    :mod (s3e / event
                        :name (s3n2 / name :op1 "DSE"))))
            :temporal (s3d / date-entity
                :month 10
                :mod (s3t / 退-01
                    :polarity -
                    :ARG0 (s3h / 暑气)
                    :aspect state))
            :mod (s3rx / 重新)
            :aspect performance))
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4c / consecutive
    :op1 (s4b / 表示-01
        :ARG0 (s4a / individual-person
            :name (s4n / name :op1 "阿耀"))
        :ARG1 (s4bu / but-91
            :ARG1 (s4g / 给-01
                :ARG0 (s4p / 人
                    :quant (s4q / 许多)
                    :example (s4o / or
                        :op1 (s4t1 / 同学
                            :temporal (s4sh / 时
                                :op1 (s4u1 / school
                                    :name (s4n2 / name :op1 "城大"))))
                        :op2 (s4t2 / 朋友
                            :place (s4u2 / school
                                :name (s4n3 / name :op1 "中大")))))
                :ARG2 s4a
                :ARG1 (s4an / and
                    :op1 (s4e1 / 鼓励-01
                        :ARG0 s4p
                        :ARG1 s4a
                        :aspect performance)
                    :op2 (s4e2 / 支持-01
                        :ARG0 s4p
                        :ARG1 s4a
                        :aspect performance)
                    :mod (s4mo / 莫大))
                :mod (s4d / 都)
                :aspect performance)
            :ARG2 (s4f / 感到-01
                :ARG0 (s4te / 老师
                    :quant (s4q2 / 一些)
                    :mod (s4sd / 时代
                        :mod (s4zx / 中学)))
                :ARG1 (s4an2 / and
                    :op1 (s4cu / 错愕-01
                        :ARG0 s4te
                        :aspect state)
                    :op2 (s4bj / 不解-00
                        :ARG0 s4te
                        :aspect state))
                :temporal (s4h / 听闻-01
                    :ARG0 s4te
                    :ARG1 (s4sh2 / 事
                        :mod (s4ci / 此))
                    :aspect performance)
                :aspect state))
        :temporal (s4ti / 提到-01
            :ARG1 (s4y / 原因
                :topic (s4j / 坚持-01
                    :ARG0 s4a
                    :aspect activity))
            :aspect performance)
        :aspect performance)
    :op2 (s4b2 / 表示-01
        :ARG0 s4a
        :reason (s4th / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s4hc / have-condition-91
            :ARG1 (s4hw / 好玩-00
                :ARG0 (s4yx / 游戏
                    :mod (s4zc / 这场)
                    :topic (s4rs / 人生))
                :mod (s4cai / 才)
                :aspect state)
            :ARG2 (s4ex / exist-91
                :ARG1 s4yx
                :ARG2 (s4dq / 大起大落)
                :aspect state))
        :aspect performance)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5c / consecutive
    :op1 (s5r / 染疫-00
        :ARG0 (s5a / individual-person
            :name (s5n / name :op1 "阿耀"))
        :condition (s5z / 震荡-00
            :ARG0 (s5y / 疫情
                :mod (s5cv / event
                    :name (s5n2 / name :op1 "COVID-19")))
            :mod (s5fu / 反复)
            :aspect process)
        :temporal (s5ye / 底
            :part-of (s5d / date-entity :year 2022))
        :aspect performance)
    :op2 (s5g / 渡过-01
        :ARG0 s5a
        :ARG1 (s5ch / festival
            :name (s5n3 / name :op1 "圣诞"))
        :place (s5jz / facility
            :name (s5n4 / name :op1 "竹篙湾" :op2 "检疫" :op3 "中心"))
        :mod (s5bd / 不得不)
        :aspect performance)
    :op3 (s5j / 坚持-01
        :ARG0 s5a
        :ARG1 (s5w / 温书-01
            :ARG0 s5a
            :aspect activity)
        :condition (s5h / have-91
            :ARG1 s5a
            :ARG2 (s5jn / 胶囊
                :mod (s5lh / 连花清瘟)
                :mod (s5zy / 只))
            :aspect state)
        :mod (s5rr / 仍然)
        :aspect activity)
    :op4 (s5k / 康复-01
        :ARG0 s5a
        :temporal (s5q / 前
            :op1 (s5yd / festival
                :name (s5n5 / name :op1 "元旦")))
        :mod (s5bg / 并)
        :aspect performance)
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6l / 落下-03
        :polarity -
        :ARG0 (s6p / person
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s6zw / 作为-02
                :ARG1 (s6b / 编者
                    :mod (s6wk / organization
                        :name (s6n / name :op1 "维基百科")))
                :aspect state))
        :ARG1 (s6gz / 工作
            :place (s6wk2 / organization
                :name (s6n2 / name :op1 "维基百科")))
        :purpose (s6h / 缓解-01
            :ARG1 (s6y / 压力)
            :aspect performance)
        :temporal (s6tx / 同时)
        :mod (s6ye / 也)
        :mod (s6yd / 一点)
        :aspect performance)
    :op2 (s6w / 完成-01
        :ARG0 s6p
        :ARG1 (s6jh / 计划
            :mod (s6mb / 目标)
            :possessor s6p
            :topic (s6zt / 专题
                :topic (s6mg / country
                    :name (s6n3 / name :op1 "美国"))))
        :mod (s6cg / 成功)
        :aspect performance)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / and
    :op1 (s7w / 完成-01
        :ARG0 (s7ay / individual-person
            :name (s7n / name :op1 "阿耀"))
        :ARG1 (s7an / and
            :op1 (s7f1 / 分卷
                :quant (s7q1 / 所有)
                :topic (s7sx / 数学)
                :mod (s7e1 / event
                    :name (s7n2 / name :op1 "DSE"))
                :temporal (s7b1 / between
                    :op1 (s7d1 / date-entity :year 1980)
                    :op2 (s7d2 / date-entity :year 2022)))
            :op2 (s7f2 / 分卷
                :quant (s7q2 / 所有)
                :topic (s7hx / 化学)
                :mod (s7e2 / event
                    :name (s7n3 / name :op1 "DSE"))
                :temporal (s7b2 / between
                    :op1 (s7d3 / date-entity :year 1984)
                    :op2 (s7d4 / date-entity :year 2022)))
            :op3 (s7f3 / 分卷
                :quant (s7q3 / 所有)
                :topic (s7yw / 英文)
                :mod (s7e3 / event
                    :name (s7n4 / name :op1 "DSE"))
                :temporal (s7b3 / between
                    :op1 (s7d5 / date-entity :year 2012)
                    :op2 (s7d6 / date-entity :year 2022))))
        :temporal (s7dl / 到-01
            :ARG1 (s7ch / 初
                :part-of (s7dm / date-entity :month 4)))
        :mod (s7yj / 已经)
        :aspect performance)
    :op2 (s7z / 做-01
        :ARG0 s7ay
        :ARG1 (s7sj / 试题
            :quant (s7dl2 / 大量)
            :mod (s7mn / 模拟))
        :mod (s7h / 还)
        :aspect performance)
    :aspect performance)

# ::snt 8
# sentence level graph:
(s8b / 表示-01
    :ARG0 (s8a / individual-person
        :name (s8n / name :op1 "阿耀"))
    :ARG2 (s8w / newspaper
        :name (s8n2 / name :op1 "维基" :op2 "新闻"))
    :ARG1 (s8i / identity-91
        :polarity -
        :ARG1 (s8y / 压力)
        :ARG2 (s8s / 事
            :quant 1
            :unit (s8u / 件)
            :mod (s8hu / 坏))
        :frequency (s8yu / 有时)
        :cause (s8t / 推动-01
            :ARG0 s8y
            :ARG1 (s8r / 人
                :quant 1
                :unit (s8u2 / 个))
            :ARG2 (s8an / and
                :op1 (s8f / 发挥-01
                    :ARG0 s8r
                    :ARG1 (s8li / 力
                        :quant (s8sy / 所有)
                        :possessor s8r)
                    :aspect performance)
                :op2 (s8bf / 爆发-01
                    :ARG0 s8r
                    :ARG1 (s8xy / 小宇宙
                        :possessor s8r)
                    :aspect performance))
            :mod (s8zy / 只有)
            :mod (s8cai / 才)
            :aspect state)
        :aspect state)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :depends-on s1d)
               (s1d :contained s1k1)
               (s1k1 :overlap s1v)
               (s1v :overlap s1z)
               (s1z :overlap s1h)
               (s1z :overlap s1j)
               (document-creation-time :before s2b)
               (s2b :after s2f)
               (s2f :after s2r)
               (s2r :after s2r2)
               (s2r2 :after s2t)
               (s2t :after s2d)
               (s2d :after s2q)
               (s2q :after s2r3)
               (document-creation-time :before s3z)
               (s3z :overlap s3b)
               (s3b :after s3j)
               (document-creation-time :before s4c)
               (s4b :after s4b2)
               (s4b :overlap s4g)
               (s4b :overlap s4f)
               (s4f :before s4h)
               (document-creation-time :before s5c)
               (s5r :after s5g)
               (s5g :overlap s5j)
               (s5j :after s5k)
               (document-creation-time :before s6a)
               (s6l :overlap s6w)
               (document-creation-time :before s7a)
               (s7w :overlap s7z)
               (document-creation-time :before s8b)
               (s8b :overlap s8i))
    :modal ((root :modal author)
            (author :full-affirmative s1k1)
            (author :full-affirmative s1v)
            (author :full-affirmative s1z)
            (author :full-affirmative s1h)
            (author :full-affirmative s1r)
            (author :full-affirmative s1j)
            (author :neutral-affirmative s1ko)
            (author :full-affirmative s2b)
            (author :full-affirmative s2f)
            (author :full-negative s2r)
            (author :full-affirmative s2x)
            (author :full-affirmative s2r2)
            (author :full-negative s2i)
            (author :full-affirmative s2t)
            (author :full-affirmative s2p)
            (author :full-affirmative s2d)
            (author :full-affirmative s2q)
            (author :full-affirmative s2r3)
            (author :full-affirmative s3z)
            (author :full-affirmative s3i)
            (author :full-affirmative s3p)
            (author :full-affirmative s3l)
            (author :full-affirmative s3r)
            (author :full-negative s3x)
            (author :full-negative s3x2)
            (author :full-affirmative s3p2)
            (author :full-affirmative s3j)
            (author :full-negative s3t)
            (author :full-affirmative s4b)
            (author :full-affirmative s4g)
            (author :full-affirmative s4e1)
            (author :full-affirmative s4e2)
            (author :full-affirmative s4f)
            (author :full-affirmative s4cu)
            (author :full-affirmative s4bj)
            (author :full-affirmative s4h)
            (author :full-affirmative s4ti)
            (author :full-affirmative s4j)
            (author :full-affirmative s4b2)
            (author :full-affirmative s4hw)
            (author :full-affirmative s4ex)
            (author :full-affirmative s5r)
            (author :full-affirmative s5z)
            (author :full-affirmative s5g)
            (author :full-affirmative s5j)
            (author :full-affirmative s5w)
            (author :full-affirmative s5h)
            (author :full-affirmative s5k)
            (author :full-negative s6l)
            (author :full-affirmative s6zw)
            (author :full-affirmative s6h)
            (author :full-affirmative s6w)
            (author :full-affirmative s7w)
            (author :full-affirmative s7z)
            (author :full-affirmative s8b)
            (author :full-negative s8i)
            (author :full-affirmative s8t)
            (author :full-affirmative s8f)
            (author :full-affirmative s8bf))
    :coref ((s1c :same-entity s2a)
            (s2a :same-entity s3a)
            (s3a :same-entity s4a)
            (s4a :same-entity s5a)
            (s5a :same-entity s6p)
            (s6p :same-entity s7ay)
            (s7ay :same-entity s8a)
            (s1w :same-entity s2w)
            (s2w :same-entity s8w)
            (s1e :same-entity s2e)
            (s2e :same-entity s3e)
            (s2u :same-entity s4u2)
            (s2u2 :same-entity s4u1)
            (s2s :same-event s3p)
            (s1s :same-entity s8y)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1a / and-91
    :op1 (s1x / 开考-01
        :ARG1 (s1x2 / 考试
            :name (s1n / name
                :op1 "香港"
                :op2 "中学"
                :op3 "文凭"
                :op4 "考试"
                :op5 "（DSE）"))
        :temporal (s1x22 / 今日
            :time (s1d / date-entity
                :month 4
                :day 21))
        :aspect performance)
    :op2 (s1x3 / 访问-01
        :ARG0 (s1n3 / newspaper
            :name (s1n4 / name
                :op1 "维基"
                :op2 "新闻"))
        :ARG1 (s1x6 / 人
            :ARG0-of (s1x7 / 参加-01
                :ARG1 s1x2
                :frequency 2
                :aspect performance)
            :mod (s1x12 / 维基人)
            :quant (s1x4 / 一)
            :unit (s1x5 / 位))
        :aspect performance)
    :op3 (s1x24 / 直言-01
        :ARG0 (s1x25 / 他
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s1b / but-91
            :op1 (s1x8 / 重考-01
                :ARG1 (s1t / test
                    :name (s1n2 / name
                        :op1 "DSE"))
                :cause-of (s1x9 / 压力
                    :degree (s1x10 / 大)
                    :affectee (s1x21 / 其
                        :refer-person 3rd
                        :refer-number singular))
                :aspect habitual)
            :op2 (s1x11 / 坚定-01
                :ARG1 (s1x13 / 目标
                    :temporal (s1x14 / 推移-01
                        :ARG1 (s1x15 / 时间)
                        :aspect process)
                    :mod (s1x17 / 考入-01
                        :ARG1 (s1u / university
                            :name (s1n5 / name
                                :op1 "香港"
                                :op2 "中文"
                                :op3 "大学"))
                        :aspect state)
                    :possessor s1x21)
                :aspect state
                :mod (s1x16 / 只)))
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2x / 表示-01
    :ARG0 (s2p / person
        :name (s2n / name
            :op1 "阿耀")
        :mod (s2a / 化名))
    :ARG1 (s2a2 / and
        :op1 (s2x2 / 发挥-01
            :ARG0 s2p
            :manner (s2x5 / 失常)
            :aspect performance
            :place (s2t2 / test
                :name (s2n4 / name
                    :op1 "DSE")
                :temporal (s2x20 / 去年)
                :part-of (s2x3 / 科
                    :quant 1)))
        :op2 (s2x6 / 入读-01
            :op1 (s2h / have-cause-91)
            :ARG0 s2p
            :ARG2 (s2u / university
                :name (s2n5 / name
                    :op1 "中大"))
            :aspect performance
            :mod (s2x11 / 无法))
        :op3 (s2x21 / 入读-01
            :ARG1 (s2x7 / 专业
                :ARG1-of (s2x8 / 感兴趣-01
                    :ARG0 s2p
                    :polarity -
                    :degree (s2f / full-affirmative)
                    :aspect state)
                :part (s2u2 / university
                    :name (s2n6 / name
                        :op1 "城大"))
                :unit (s2x22 / 个)
                :quant (s2x23 / 一))
            :mod (s2x18 / 只能)
            :aspect performance)
        :op4 (s2x12 / 痛苦-01
            :ARG0 s2p
            :ARG1 (s2x9 / 此)
            :degree (s2x13 / 十分)
            :aspect state)
        :op5 (s2x14 / 退学-01
            :ARG0 s2p
            :temporal (s2x15 / 后
                :op1 (s2x16 / 入学-01
                    :ARG0 s2p
                    :temporal (s2x10 / 月
                        :quant 1
                        :unit (s2x17 / 个))
                    :aspect performance))
            :purpose (s2x19 / 重考-01
                :ARG1 (s2x4 / DSE)
                :aspect process)
            :aspect performance
            :temporal (s2x24 / 最后)
            :mod (s2x25 / 下定决心)))
    :ARG2 (s2n2 / newspaper
        :name (s2n3 / name
            :op1 "维基"
            :op2 "新闻"))
    :aspect state)

# ::snt 3
# sentence level graph:
(s3c / consecutive
    :op1 (s3b2 / but-91
        :ARG1 (s3x16 / 直言-01
            :ARG0 (s3p / person
                :name (s3n / name
                    :op1 "阿耀"))
            :ARG1 (s3i2 / identity-91
                :ARG1 (s3x20 / 这
                    :refer-number singular)
                :ARG2 (s3x21 / 决定
                    :quant (s3x23 / 一)
                    :unit (s3x24 / 个)
                    :cause-of (s3x17 / 痛苦-01)))
            :aspect performance)
        :ARG2 (s3x18 / 痛苦-01
            :ARG0 (s3x19 / 他
                :refer-person 3rd
                :refer-number singular)
            :cause (s3x22 / 读-01
                :ARG1 (s3x25 / 专业
                    :ARG1-of (s3x26 / 喜欢-01
                        :polarity -
                        :aspect state))
                :place (s3x27 / 学校
                    :ARG1-of (s3x28 / 喜欢-01
                        :polarity -
                        :aspect state))
                :aspect state)
            :aspect state
            :degree (s3x9 / 更)))
    :op2 (s3x / 加入-01
        :ARG0 s3x19
        :ARG1 (s3x3 / 队伍
            :mod (s3x4 / 考生
                :mod (s3d / DSE)))
        :ARG0-of (s3x2 / 重新-01)
        :aspect performance
        :temporal (s3m / month
            :time (s3x6 / 十月)
            :mod (s3x5 / 暑气
                :ARG1-of (s3x8 / 退-01
                    :aspect performance)))))

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4x / 表示-01
        :ARG0 (s4p / person
            :name (s4n3 / name
                :op1 "阿耀"))
        :ARG1 (s4x22 / 给-01
            :ARG0 (s4a3 / and
                :op1 (s4x28 / 同学
                    :place (s4u2 / university
                        :name (s4n2 / name
                            :op1 "城大")))
                :op2 (s4x27 / 朋友
                    :place (s4u / university
                        :name (s4n / name
                            :op1 "中大"))))
            :ARG1 (s4a2 / and
                :op1 (s4x25 / 鼓励
                    :mod (s4x26 / 莫大))
                :op2 (s4x24 / 支持))
            :ARG2 (s4x23 / 他
                :refer-number singular
                :refer-person 3rd))
        :topic (s4x2 / 原因
            :mod (s4x3 / 坚持)
            :ARG1-of (s4x4 / 提到-01
                :aspect performance))
        :aspect performance)
    :ARG2 (s4x5 / 感到-01
        :ARG0 (s4x6 / 中学老师
            :quant "一些")
        :ARG1 (s4a / and
            :op1 (s4x7 / 错愕)
            :op2 (s4x8 / 不解))
        :temporal (s4x9 / 听闻-01
            :ARG1 (s4x10 / 事
                :quant (s4x11 / 此
                    :refer-number singular))
            :aspect performance)
        :aspect performance
        :topic-of (s4x12 / 表示-01
            :ARG0 (s4x13 / 阿耀)
            :ARG1 (s4q / quote
                :content (s4x14 / 好玩-01
                    :ARG0 (s4x15 / 人生
                        :ARG1-of (s4i2 / identity-91
                            :ARG2 (s4x16 / 游戏
                                :quant (s4x17 / 这)
                                :unit (s4x18 / 场))))
                    :aspect performance
                    :condition (s4x19 / 大起大落)))
            :aspect performance)))

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5c / consecutive
        :op1 (s5x / 染疫-00
            :ARG0 (s5i2 / individual-person
                :name (s5n / name
                    :op1 "阿耀"))
            :year (s5x2 / 2022
                :part-of (s5x3 / 年底))
            :aspect performance)
        :op2 (s5x7 / 渡过-01
            :ARG1 (s5f / festival
                :name (s5n2 / name
                    :op1 "圣诞"))
            :place (s5g / government-organization
                :name (s5n3 / name
                    :op1 "竹篙湾"
                    :op2 "检疫"
                    :op3 "中心"))
            :aspect performance)
        :temporal (s5x4 / 震荡-01
            :ARG0 (s5x6 / 疫情
                :mod (s5c2 / covid-19))
            :mod (s5x5 / 反复)
            :aspect performance)
        :mod (s5x8 / 不得不))
    :op2 (s5a2 / and
        :op1 (s5h / have-condition-91
            :op1 (s5x9 / 温书-00
                :ARG1-of (s5x12 / 坚持-01
                    :mod (s5x13 / 仍然)
                    :aspect state)
                :aspect performance)
            :op2 (s5h2 / have-91
                :ARG2 (s5p / product
                    :name (s5n5 / name
                        :op1 "连花清瘟"
                        :op2 "胶囊"))
                :mod (s5x14 / 只)))
        :op2 (s5x10 / 康复-01
            :temporal (s5x11 / 前
                :op1 (s5f2 / festival
                    :name (s5n4 / name
                        :op1 "元旦")))
            :aspect performance)))

# ::snt 6
# sentence level graph:
(s6a / and
    :op1 (s6x / 落下-01
        :ARG0 (s6x6 / 他
            :refer-person 3rd
            :refer-number singular
            :ARG0-of (s6x7 / 编者
                :mod (s6x8 / 维基百科)))
        :ARG1 (s6w2 / 工作
            :mod (s6w3 / 维基百科))
        :degree (s6x2 / 一点)
        :aspect performance)
    :op2 (s6x3 / 完成-01
        :ARG0 s6x6
        :ARG1 (s6g / 计划
            :mod (s6g2 / 目标)
            :topic (s6t / 专题
                :mod (s6c / country
                    :name (s6n / name
                        :op1 "美国"))))
        :manner (s6x4 / 成功)
        :aspect performance)
    :temporal (s6t2 / 同时)
    :purpose (s6x5 / 缓解-01
        :ARG1 (s6y / 压力)
        :aspect performance))

# ::snt 7
# sentence level graph:
(s7a / and
    :ARG1 (s7x / 完成-01
        :ARG0 (s7p / person
            :name (s7n / name
                :op1 "阿耀"))
        :ARG1 (s7a2 / and
            :op1 (s7x2 / 分卷
                :ARG1 (s7d3 / date-interval)
                :mod (s7x3 / 数学)
                :mod (s7x4 / DSE)
                :mod (s7x9 / 至-01
                    :ARG1 (s7x10 / 2022年)
                    :ARG2 (s7x16 / 1980年)
                    :quant (s7x17 / 所有)))
            :op2 (s7x5 / 分卷
                :mod (s7d / DSE)
                :mod (s7x6 / 化学)
                :mod (s7x18 / 至-01
                    :ARG1 (s7x19 / 2022年)
                    :ARG2 1984
                    :quant (s7x20 / 所有)))
            :op3 (s7x7 / 分卷
                :mod (s7d2 / DSE)
                :mod (s7x8 / 英文)
                :mod (s7x21 / 至-01
                    :ARG1 (s7x22 / 2022年)
                    :ARG2 (s7x23 / 2012))))
        :aspect performance)
    :ARG2 (s7x12 / 做-01
        :ARG0 s7p
        :ARG1 (s7x13 / 试题
            :mod (s7x14 / 模拟)
            :quant (s7x15 / 大量)))
    :temporal (s7m / month
        :part (s7x11 / 初)
        :quant 4))

# ::snt 8
# sentence level graph:
(s8x / 表示-01
    :ARG0 (s8p / person
        :name (s8n / name
            :op1 "阿耀"))
    :ARG2 (s8n2 / newspaper
        :name (s8n3 / name
            :op1 "维基"
            :op2 "新闻"))
    :quote (s8i3 / identity-91
        :ARG1 (s8x18 / 压力)
        :ARG2 (s8x15 / 坏事
            :unit (s8x16 / 件)
            :quant (s8x17 / 一))
        :cause (s8h / have-condition-91
            :ARG1 (s8x2 / 推动-01
                :ARG0 (s8x3 / 压力)
                :ARG1 (s8x4 / 人
                    :quant (s8x5 / 一)
                    :unit (s8x6 / 个))
                :ARG2 (s8a / and
                    :op1 (s8x7 / 发挥-01
                        :ARG1 (s8x8 / 力
                            :mod (s8x9 / 所有)
                            :possessor-of (s8x10 / 他
                                :refer-person 3rd
                                :refer-number singular))
                        :aspect performance)
                    :op2 (s8x11 / 爆发-01
                        :ARG0 (s8x12 / 小宇宙
                            :possessor-of (s8s / s8x16))
                        :aspect performance))
                :aspect process)
            :ARG2 (s8x13 / 压力))
        :temporal (s8x14 / 有时)
        :aspect state
        :degree downtoner)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1x11)
        (document-creation-time :before s1x)
        (present-reference :depends-on s1x17)
        (s2x14 :before s2x16)
        (s2x14 :after s2x19)
        (s2x6 :after s2x12)
        (s2x12 :after s2x14)
        (document-creation-time :before s2x)
        (s2x :before s2x2)
        (document-creation-time :overlap s3x18)
        (document-creation-time :depends-on s3x16)
        (document-creation-time :overlap s3x28)
        (document-creation-time :before s3x)
        (document-creation-time :depends-on s3x8)
        (document-creation-time :depends-on s4x14)
        (s3x16 :depends-on s4x4)
        (s4x4 :depends-on s4x)
        (s4x :before s4x22)
        (s4x22 :overlap s4x5)
        (s4x5 :after s4x12)
        (document-creation-time :overlap s5x2)
        (document-creation-time :overlap s5x)
        (s5x :after s5x3)
        (s5x3 :depends-on s5x6)
        (s5x3 :after s5x8)
        (s5x3 :depends-on s6t2)
        (s6t2 :depends-on s6x)
        (s6t2 :depends-on s6x3)
        (s5x8 :after s7x)
        (s7x :overlap s7x12)
        (s2x :depends-on s8x))
    :modal ((root :modal author)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x14)
        (author :full-affirmative s1x17)
        (author :full-affirmative s1x)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x11)
        (author :full-affirmative s1x24)
        (author :full-affirmative s1x11)
        (author :full-affirmative s2x14)
        (author :full-affirmative s2x)
        (root :modal author)
        (author :partial-negative s2x2)
        (author :full-negative s2x6)
        (author :full-affirmative s2x8)
        (author :full-affirmative s2x21)
        (author :full-affirmative s2x12)
        (author :full-affirmative s2x16)
        (author :full-affirmative s2x19)
        (author :full-affirmative s2x14)
        (author :full-affirmative s2x12)
        (root :modal author)
        (author :full-affirmative s3x16)
        (author :full-affirmative s3x18)
        (author :full-affirmative s3x)
        (author :full-affirmative s3x26)
        (author :full-affirmative s3x28)
        (author :full-affirmative s3x22)
        (author :full-negative s3x8)
        (author :full-negative s3x8)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x5)
        (author :full-affirmative s4x4)
        (author :full-affirmative s4x9)
        (author :full-affirmative s4x14)
        (author :full-affirmative s4x12)
        (author :full-affirmative s4x14)
        (root :modal author)
        (author :full-affirmative s5x)
        (author :full-affirmative s5x3)
        (author :full-affirmative s5x6)
        (author :full-affirmative s5x8)
        (root :modal author)
        (author :full-negative s6x)
        (author :full-affirmative s6x3)
        (author :full-affirmative s6x5)
        (root :modal author)
        (author :full-affirmative s7x)
        (author :full-affirmative s7x12)
        (root :modal author)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8p)
        (author :full-negative s8i3)
        (author :full-negative s8p)
        (s8p :full-affirmative s8x))
    :coref ((s1x6 :same-entity s1x25)
        (s1x6 :same-entity s2p)
        (s1x6 :same-entity s6x6)
        (s8x4 :same-entity s8x10)))

### Differences between run 1 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人 ... (37 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 event; event; event :name name; 开考-00 :temporal 今日; 开考-00 :temporal date-entity; 开考-00 :aspect performance; and :op2 访问-01; 访问-01 :ARG1 考生; 考生; 考生 :quant 1; 考生 :unit 位 ... (38 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 表示-01 :ARG1 and; and; and :op1 发挥-01; 发挥-01 :ARG0 person; 发挥-01 :place test; test; test :name name; test :temporal 去年; 科 :part test; and :op2 入读-01 ... (44 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 化名; 表示-01 :ARG1 consecutive; consecutive; consecutive :op1 发挥-01; 发挥-01 :ARG0 individual-person; 发挥-01 :topic 科; 发挥-01 :place event; event; event :name name; 发挥-01 :temporal 去年; consecutive :op2 入读-01 ... (53 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; identity-91 :ARG1 这; 这; 这 :refer-number singular; 决定 :quant 一; 一; 痛苦-01 :cause 决定; but-91 :ARG2 痛苦-01; 痛苦-01 :ARG0 他; 他 ... (15 more)
  you have, the gold does not: 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 consecutive; but-91 :ARG1 identity-91; identity-91 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 决定 :quant 1; 痛苦-01 :ARG0 决定; identity-91 :aspect state; but-91 :ARG2 让-02; 让-02 ... (21 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; 同学 :place university; university; university :name name; and :op2 朋友; 朋友 :place university; university; university :name name ... (44 more)
  you have, the gold does not: and :op1 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :temporal 提到-01; 提到-01 :ARG0 implicit-argument; implicit-argument; 原因 :topic 坚持-01; 坚持-01; 坚持-01 :ARG0 individual-person; 坚持-01 :aspect state; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 人 ... (64 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and; and :op1 consecutive; 染疫-00 :year 2022; 2022; 年底 :part 2022; 年底; 渡过-01 :place government-organization; government-organization; government-organization :name name; consecutive :temporal 震荡-01; 震荡-01; 震荡-01 :ARG0 疫情; 疫情 :mod covid-19; covid-19 ... (21 more)
  you have, the gold does not: 染疫-00 :cause 震荡-00; 震荡-00; 震荡-00 :ARG0 疫情; 疫情 :mod disease; disease; disease :name name; name :op1 "COVID-19"; 震荡-00 :mod 反复; 震荡-00 :aspect process; 染疫-00 :temporal 底; 底; date-entity :part 底; date-entity; date-entity :year 2022 ... (24 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance ... (5 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :polarity -; 落下-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 作为-02 :ARG0 person; 作为-02; 作为-02 :ARG1 编者; 编者 :mod organization; organization; organization :name name; name :op1 "维基百科" ... (19 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; date-interval; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年; 1980年; 至-01 :quant 所有; 分卷 :mod 至-01 ... (17 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :quant 所有; 分卷 :temporal between; between; between :op1 date-entity; date-entity; date-entity :year 1980; between :op2 date-entity; date-entity; date-entity :year 2022; 分卷 :quant 所有 ... (29 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 人 :quant 一; 一 ... (13 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 identity-91; identity-91 :polarity -; identity-91 :ARG2 事; 事; 事 :quant 1; 事 :unit 件; 事 :mod 坏; 坏; identity-91 :frequency 有时; identity-91 :cause 推动-01; 压力 :mod 只有 ... (9 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 考入-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :full-affirmative 退学-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)) ... (29 more)
  you have, the gold does not: (document-creation-time :overlap 今日(s1)); (今日(s1) :overlap date-entity(s1)); (document-creation-time :overlap 开考-00(s1)); (document-creation-time :before 访问-01(s1)); (document-creation-time :overlap 直言-01(s1)); (直言-01(s1) :overlap have-mod-91(s1)); (直言-01(s1) :overlap 坚定-01(s1)); (访问-01(s1) :before 参加-01(s1)); (have-mod-91(s1) :overlap 重考-00(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative have-mod-91(s1)); (author :full-affirmative 重考-00(s1)); (author :neutral-affirmative 考入-01(s1)); (表示-01(s2) :after 发挥-01(s2)); (发挥-01(s2) :after 入读-01(s2)); (入读-01(s2) :after 入读-01(s2)); (入读-01(s2) :after 感到-01(s2)); (感到-01(s2) :after 下定-01(s2)); (下定-01(s2) :after 退学-01(s2)); (下定-01(s2) :after 重考-00(s2)); (下定-01(s2) :before 入学-00(s2)); (author :full-affirmative 发挥-01(s2)); (author :full-affirmative 希望-01(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下定-01(s2)); (下定-01(s2) :unspecified 退学-01(s2)); (下定-01(s2) :unspecified 重考-00(s2)) ... (58 more)

### Differences between run 2 and the gold

Sentence 1 (香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 )
  the gold has, you do not: and-91; and-91 :op1 开考-01; 开考-01; 开考-01 :ARG1 考试; 考试; 考试 :name name; name :op5 "（DSE）"; 开考-01 :temporal 今日; 今日 :time date-entity; 开考-01 :aspect performance; and-91 :op2 访问-01; 访问-01 :ARG1 人; 人; 参加-01 :ARG0 人 ... (32 more)
  you have, the gold does not: and; and :op1 开考-00; 开考-00; 开考-00 :ARG1 event; event; event :name name; identity-91 :ARG1 event; identity-91; identity-91 :ARG2 event; event; event :name name; 开考-00 :temporal 今日; 开考-00 :temporal date-entity; 开考-00 :aspect performance ... (39 more)
Sentence 2 (阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一)
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; person :mod 化名; 表示-01 :ARG1 and; and; and :op1 发挥-01; 发挥-01; 发挥-01 :ARG0 person; 发挥-01 :manner 失常; 失常; 发挥-01 :aspect performance; 发挥-01 :place test; test ... (49 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; individual-person :mod 化名; 表示-01 :ARG1 consecutive; consecutive; consecutive :op1 失常-00; 失常-00; 失常-00 :ARG0 科; event :part 科; event; event :name name; 失常-00 :temporal 去年; 失常-00 :aspect performance ... (62 more)
Sentence 3 (阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ，)
  the gold has, you do not: but-91 :ARG1 直言-01; 直言-01 :ARG0 person; person; person :name name; 直言-01 :ARG1 identity-91; identity-91 :ARG1 这; 这; 这 :refer-number singular; 决定 :quant 一; 一; 痛苦-01 :cause 决定; but-91 :ARG2 痛苦-01; 痛苦-01 :ARG0 他; 他 ... (18 more)
  you have, the gold does not: 直言-01 :ARG0 individual-person; individual-person; individual-person :name name; 直言-01 :ARG1 consecutive; but-91 :ARG1 identity-91; identity-91 :ARG1 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 决定 :quant 1; 痛苦-01 :ARG0 决定; identity-91 :aspect state; but-91 :ARG2 让-02; 让-02 ... (27 more)
Sentence 4 (提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ，)
  the gold has, you do not: but-91 :ARG1 表示-01; 表示-01 :ARG0 person; person; person :name name; 表示-01 :ARG1 给-01; 给-01 :ARG0 and; and :op1 同学; 同学 :place university; university; university :name name; and :op2 朋友; 朋友 :place university; university; university :name name ... (40 more)
  you have, the gold does not: consecutive; consecutive :op1 表示-01; 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 but-91; but-91 :ARG1 给-01; 给-01 :ARG0 人; 人; 人 :quant 许多; 许多; 人 :example or; or; or :op1 同学 ... (71 more)
Sentence 5 (在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊)
  the gold has, you do not: and; and :op1 consecutive; 染疫-00 :year 2022; 2022; 年底 :part 2022; 年底; 渡过-01 :place government-organization; government-organization; government-organization :name name; consecutive :temporal 震荡-01; 震荡-01; 震荡-01 :ARG0 疫情; 疫情 :mod covid-19; covid-19 ... (20 more)
  you have, the gold does not: 染疫-00 :condition 震荡-00; 震荡-00; 震荡-00 :ARG0 疫情; 疫情 :mod event; event; event :name name; name :op1 "COVID-19"; 震荡-00 :mod 反复; 震荡-00 :aspect process; 染疫-00 :temporal 底; 底; date-entity :part 底; date-entity; date-entity :year 2022 ... (25 more)
Sentence 6 (同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。)
  the gold has, you do not: and :op1 落下-01; 落下-01; 落下-01 :ARG0 他; 他; 他 :refer-person 3rd; 他 :refer-number singular; 编者 :ARG0 他; 编者 :mod 维基百科; 维基百科; 落下-01 :ARG1 工作; 工作 :mod 维基百科; 维基百科; 落下-01 :degree 一点; 落下-01 :aspect performance ... (5 more)
  you have, the gold does not: and :op1 落下-03; 落下-03; 落下-03 :polarity -; 落下-03 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 作为-02 :ARG0 person; 作为-02; 作为-02 :ARG1 编者; 编者 :mod organization; organization; organization :name name; name :op1 "维基百科" ... (19 more)
Sentence 7 (到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE )
  the gold has, you do not: and :ARG1 完成-01; 完成-01 :ARG0 person; person; person :name name; 分卷 :ARG1 date-interval; date-interval; 分卷 :mod 数学; 分卷 :mod DSE; DSE; 分卷 :mod 至-01; 至-01; 至-01 :ARG1 2022年; 2022年; 至-01 :ARG2 1980年 ... (26 more)
  you have, the gold does not: and :op1 完成-01; 完成-01 :ARG0 individual-person; individual-person; individual-person :name name; 分卷 :quant 所有; 分卷 :topic 数学; 分卷 :mod event; event; event :name name; name; name :op1 "DSE"; 分卷 :temporal between; between; between :op1 date-entity ... (50 more)
Sentence 8 (阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 )
  the gold has, you do not: 表示-01 :ARG0 person; person; person :name name; 表示-01 :quote identity-91; identity-91 :ARG2 坏事; 坏事; 坏事 :unit 件; 坏事 :quant 一; 一; identity-91 :cause have-condition-91; have-condition-91; have-condition-91 :ARG1 推动-01; 压力; 人 :quant 一 ... (14 more)
  you have, the gold does not: 表示-01 :ARG0 individual-person; individual-person; individual-person :name name; 表示-01 :ARG1 identity-91; identity-91 :polarity -; identity-91 :ARG2 事; 事; 事 :quant 1; 事 :unit 件; 事 :mod 坏; 坏; identity-91 :frequency 有时; identity-91 :cause 推动-01; 人 :quant 1 ... (11 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :overlap 坚定-01(s1)); (document-creation-time :before 开考-01(s1)); (present-reference :depends-on 考入-01(s1)); (author :full-affirmative 参加-01(s1)); (author :full-affirmative 重考-01(s1)); (author :full-affirmative 推移-01(s1)); (author :full-affirmative 考入-01(s1)); (author :full-affirmative 开考-01(s1)); (author :full-affirmative 坚定-01(s1)); (人(s1) :same-entity 他(s1)); (退学-01(s2) :before 入学-01(s2)); (退学-01(s2) :after 重考-01(s2)); (入读-01(s2) :after 痛苦-01(s2)); (痛苦-01(s2) :after 退学-01(s2)); (表示-01(s2) :before 发挥-01(s2)); (author :partial-negative 发挥-01(s2)); (author :full-affirmative 感兴趣-01(s2)); (author :full-affirmative 入学-01(s2)); (author :full-affirmative 重考-01(s2)); (author :full-affirmative 退学-01(s2)); (author :full-affirmative 痛苦-01(s2)); (人(s1) :same-entity person(s2)); (document-creation-time :overlap 痛苦-01(s3)); (document-creation-time :depends-on 直言-01(s3)); (document-creation-time :overlap 喜欢-01(s3)); (document-creation-time :before 加入-01(s3)); (document-creation-time :depends-on 退-01(s3)); (author :full-affirmative 喜欢-01(s3)) ... (29 more)
  you have, the gold does not: (document-creation-time :depends-on date-entity(s1)); (date-entity(s1) :contained 开考-00(s1)); (开考-00(s1) :overlap 访问-01(s1)); (访问-01(s1) :overlap 直言-01(s1)); (直言-01(s1) :overlap have-mod-91(s1)); (直言-01(s1) :overlap 坚定-01(s1)); (author :full-affirmative 开考-00(s1)); (author :full-affirmative have-mod-91(s1)); (author :full-affirmative 重考-00(s1)); (author :neutral-affirmative 考入-01(s1)); (表示-01(s2) :after 失常-00(s2)); (失常-00(s2) :after 入读-01(s2)); (入读-01(s2) :after 入读-01(s2)); (入读-01(s2) :after 感到-01(s2)); (感到-01(s2) :after 下定-01(s2)); (下定-01(s2) :after 退学-01(s2)); (退学-01(s2) :after 重考-00(s2)); (author :full-affirmative 失常-00(s2)); (author :full-affirmative 希望-02(s2)); (author :full-negative 感兴趣-01(s2)); (author :full-affirmative 感到-01(s2)); (author :full-affirmative 下定-01(s2)); (author :full-affirmative 重考-00(s2)); (考生(s1) :same-entity individual-person(s2)); (newspaper(s1) :same-entity newspaper(s2)); (event(s1) :same-entity event(s2)); (document-creation-time :before 直言-01(s3)); (直言-01(s3) :overlap but-91(s3)) ... (50 more)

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
