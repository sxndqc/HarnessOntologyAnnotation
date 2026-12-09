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
- Book-title marks 《 》 are ops in video-game titles: `(game :name (name :op1 "《" :op2 "名" … :op15 "》"))`. They are not ops in titles of TV episodes or shows, nor in names of laws or newspapers in biographies (gold doc 13: `(newspaper "解放军报")`, `(law "国歌法")`, `(magazine "音乐" "周报")`). The gold also left the “ ” out of a quoted event name in doc 13 s22: `(show "中国" "首届" … "展演")`.
  - Quotation marks inside a show name are ops: `"“" "危险" "女人" "”" "巡回" "演唱会"`.
  - A quoted headline 「…」 that names an article → `publication`, with every token as an op.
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
- **Stative adjectives with an entry are events with their subject as `:ARG0`:** 奇怪-01, 真实-01, 废弃-01, 可疑-01, 不同-01, 特殊-01, 特别-01, 接着-01, 不错-01, 荒唐-01, 显著-01, 严重-01, 众多-01, 有限-01.
  - Example: `(事件 :ARG0-of (奇怪-01))`.
  - 此 游戏 的 销量 不错 → `(不错-01 :ARG0 (销量 :mod (游戏 …)))`, not have-mod-91.
  - Use `have-mod-91` only for words without an entry.
  - 最 X → `:ARG1-of (have-degree-91 :ARG2 (X) :ARG3 (最))`.
  - 销量 第六 高 → `(销量 :ARG1-of (have-degree-91 :ARG2 (高) :ARG3 (ordinal-entity :value 6)))`.
- **Reported speech:** in stories and plot summaries, every event inside the content of 称/表示/声称/告诉/写道/宣布 carries `:quote <the reporting event's variable>`. In news and wiki text (指, 表示, 写道, 估计, 说 by officials or agencies) write no `:quote` on the content events, and attach them to `author` (gold docs 8 and 9).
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
  - **Complements of 决定, 协助, 需要, 让 and 须/必须, and purpose clauses (为了 X), take `:unspecified` from their governing event:** `(决定-01 :unspecified 协助-02)`, `(协助-02 :unspecified 寻找-01)`, `(来到-01 :unspecified 调查-01)`, `(让-02 :unspecified 移动-01)`.
    - The governing event itself is `(agent-entity :full-affirmative governing-event)`, with `(author :full-affirmative agent-entity)`.
    - Never write `partial-affirmative` for these.
  - Any other event as conceiver is wrong.
- 能/可以/可 + V (可 追溯, 可 接收) and 可能 + V → `(author :neutral-affirmative V)`, on the enabling predicate (让-02) when there is one. Write no possible-01 node, and never full- or partial-affirmative.
- 可 as a predicate → `可-02`. 不太可能 → `neutral-negative`. 难以/无法 + V → the V with `:polarity -` and `(author :full-negative V)` (gold doc 8 s12, s13). 可能/似乎/或许 + V → `(author :neutral-affirmative V)`, never partial-affirmative, never the speaker as conceiver.
- Content of a quoted speaker: in news text (docs 5, 6 and 7 of the practice) the gold attaches the content events directly to the author: `(author :full-affirmative content-event)`, `(author :full-negative negated-content)`. This holds even under 表示, 称, 提醒, 要求 and 禁止. Do not make speakers, documents or reporting events conceivers there.
  - Hearsay from a cited news source → `(paper :partial-affirmative content-event)`.
  - 将会/会 for scheduled or rule-governed outcomes (game rules) stays `full-affirmative`.
- **Discourse connectives:**
  - **但/但是/可是/然而 opening a sentence → `(but-91 :ARG1 clause)`.** The latest gold used ARG1 (s5, s9, s13, s37, s43, s46; once ARG2 in s28). Earlier gold also used ARG2.
  - **X ， 但 Y inside one sentence → `(but-91 :ARG1 X :ARG2 Y)`.** Both runs wrote `and-but` in s20, s22, s25 and s32. Never use and-but, and-contrast or have-concession-91 for 但.
  - 虽然/尽管 X，但 Y → `(but-91 :ARG1 X :ARG2 Y)`. 即使 → `:concession`. 不是 X 而是 Y → `and-but`, the one exception.
  - 却 / 则 / 便 / 更 / 还 / 亦 / 也 → `:mod (word)` on the event.
- **因/因为/由于 X ，Y and 受 X 影响 (而) Y → `(Y … :cause X)` on the result event**, never `:reason` and not have-reason-91 (gold doc 5 s5 and s6, doc 6 s10, doc 8 s2: 受 风暴 影响 ， 降 暴雨 → `(降-01 … :cause (影响-01 …))`). 他们 因此 来到 → `:reason (thing :refer-person 3rd :refer-number singular)`.
  - 原因 是 因 X 而 来 → `(来到-01 … :reason (邀请-01 …))`, not identity-91 with 原因.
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
  - X 后 → `:temporal (后 :op1 X)`; X 前 → `(前 :op1 X)`; X 期间 → `(期间 :op1 X)`; X 时 → `(时 :op1 X)`; 直到 X → `(直到 :op1 X)`; 截至 date → `:temporal (截至 :op1 (date-entity …))`.
  - **25 年前 → `(前 :op1 (temporal-quantity :quant 25 :unit (年)))`.** Never use relative-position.
  - 发布 后 的 一个 星期 → `(星期 :quant 1 :unit (个) :duration-of (后 :op1 (发布-01)))`. 2009 年 2 月 第二个 星期 → `(星期 :ord (ordinal-entity :value 2) :temporal (date-entity :year 2009 :month 2))`.
  - Dates: `(date-entity :year 2023 :month 10 :day 7)`. 1930 年代 → `:era 1930`. 20 世纪 30 年代 → `:decade 30 :century 20`. 1968 年 底 → `(底 :part-of (date-entity :year 1968))`.
  - Keep 今日, 当时, 当年, 当晚, 目前, 之后, 其后 and 早前 as word nodes.
  - Frequency: 每天 两次 → `(rate-entity-91 :ARG1 2 :ARG2 (temporal-quantity :quant 1 :unit (天)))`.
- **Non-verbal clauses:**
  - "A 是/为 B", apposition and 即 X → `identity-91` (ARG1 A, ARG2 B). 发现 真凶 为 X → `(发现-01 :ARG1 (identity-91 :ARG1 (真凶) :ARG2 X))`.
  - 并非/不是 B → identity-91 with `:polarity -`.
  - **"X 有 N 个 Y" (features, parts or members of X) and thetic "Loc 有 X" → `exist-91` (ARG1 X or the location, ARG2 Y).**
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
  - Example: `(individual-person … :ARG1-of (have-org-role-91 :ARG2 org :ARG3 (总统 :mod (前))))`.
  - A role noun without a named holder: `(编辑 :ARG3-of (have-org-role-91 :ARG2 (刊 :mod (该))))`.
  - Positions of power in a place (掌权者 of an island) are not org roles; use 掌权-01 as above.
- **TV, film and game texts:**
  - 第 5 集 of 系列 3 → `(集 :ord (ordinal-entity :value 5) :part-of (系列 :ord (ordinal-entity :value 3) :part-of (show …)))`.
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
  - **Narrative progress: link each sentence's main event to the previous sentence's main event as `(previous :after current)`.**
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
- 在 + event or meeting + 上/中 (在 活动 上, 在 开发商 大会 上) → `:place (活动)` directly, with no 上 node. Keep `(上 :op1 X)` for physical places.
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

## Edits so far (most recent last)

- applied modify: Gold doc 12 used broadcast-program for TV channels and programs
- applied add: Gold doc 12 s3, s24, s30; the runs wrote show, book or company
- applied add: Run 1 put ( CRTC ) and the whole 简称 aside inside the name ops
- applied modify: Both runs wrote implicit-argument :example for 如 + clause
- applied add: Run 1 wrote :ARG1-of 位于-01 on the located buildings
- applied modify: Gold doc 12 s3 and s5 and doc 11 s16 used neutral-affirmative; the runs wrote full or partial
- applied modify: Run 2 wrote unspecified for 计划 complements in wiki doc 12
- applied add: Both runs put :quote and 认为 as conceiver in doc 11 s24 and s25; run 2 did the same under 宣布
- applied add: Run 2 kept 进行-01 in doc 12 s12 and s17
- applied add: Gold doc 12 s20 and s28; the runs wrote bare clock nodes, h11m30 and 同年 nodes
- applied modify: Gold doc 13 used individual-person for every 他; both runs wrote person
- applied modify: Gold doc 13 typed 解放军 军乐团 as armed-organization; the runs wrote social-group or military
- applied add: Gold doc 13 s2, s3, s20, s24, s26; both runs wrote :part-of
- applied add: Gold doc 13 s2 and s20; the runs nested 至 under 间
- applied add: Gold doc 13 s20; both runs wrote polarity and :mod 再
- applied add: Both runs put :quote and speaker conceivers in doc 13
- applied modify: Gold doc 13 dropped 《》 and “” marks; the runs kept them
- applied modify: Gold doc 13 s3, s21, s26, s35, s38; the runs dropped 届 or put the ordinal inside the name
- applied add: Gold doc 13 s17 and s39
- applied add: The runs used 呼吁-02 with ARG1, 了解-01, 评价-01, 聘为-01 and ARG1 for 立法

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
            :name (s1n / name :op1 "天桥" :op2 "骄子" :op3 "第十一季"))
        :ARG2 (s1j / 节目
            :quant 1
            :unit (s1u / 个)
            :topic (s1d / 设计-01
                :ARG1 (s1t / 时装)
                :aspect state)
            :mod (s1r / 实境)
            :mod (s1c / 竞赛))
        :aspect state)
    :op2 (s1p / 首播-01
        :ARG0 (s1k / country
            :name (s1n2 / name :op1 "美国"))
        :ARG1 s1s
        :temporal (s1e / date-entity :year 2013 :month 1 :day 24)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 有别于-00
        :ARG0 (s2c / 本季)
        :ARG1 (s2d / 季
            :mod (s2e / 以往)
            :quant (s2f / 各))
        :aspect state)
    :op2 (s2g / identity-91
        :ARG1 s2c
        :ARG2 (s2h / 赛季
            :mod (s2i / 团体))
        :aspect state)
    :op3 (s2j / 进行-04
        :ARG0 (s2k / 挑战赛
            :quant (s2l / 所有))
        :manner (s2m / 形式
            :mod (s2n / 队制))
        :mod (s2o / 都)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / identity-91
        :ARG1 (s3c / 主持人
            :mod (s3d / 本季))
        :ARG2 (s3e / individual-person
            :name (s3n / name :op1 "海蒂·克隆")
            :ARG1-of (s3f / identity-91
                :ARG2 (s3g / 名模
                    :mod (s3h / 超级))))
        :mod (s3i / 同样)
        :aspect state)
    :op2 (s3j / 担任-01
        :ARG0 (s3p / person :refer-person 3rd :refer-number singular)
        :ARG1 (s3k / 评审
            :mod (s3l / 常座))
        :companion (s3m / 总监
            :mod (s3o / 专栏
                :mod (s3q / 时尚))
            :ARG3-of (s3r / have-org-role-91
                :ARG2 (s3s / magazine
                    :name (s3t / name :op1 "美丽佳人"))))
        :aspect state)
    :op3 (s3u / 取代-01
        :ARG0 (s3v / 设计师)
        :ARG1 (s3w / individual-person
            :name (s3x / name :op1 "迈可·寇斯"))
        :place (s3y / 位置
            :part-of (s3z / 评审
                :mod (s3aa / 常座)))
        :temporal (s3ab / 起
            :op1 (s3ac / 本季))
        :aspect performance)
    :op4 (s3ad / identity-91
        :ARG1 (s3ae / individual-person
            :name (s3af / name :op1 "提姆·冈恩"))
        :ARG2 (s3ag / 顾问
            :mod (s3ah / 指导)
            :possessor s3v)
        :mod (s3ai / 却)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4e / exist-91
    :ARG1 (s4b / 本季)
    :ARG2 (s4d / 设计师
        :quant 16
        :unit (s4u / 位)
        :ARG0-of (s4c / 争取-01
            :ARG1 (s4h / 头衔
                :possessor (s4g / 冠军))
            :aspect activity))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 得到-01
        :ARG0 (s5c / 设计师
            :mod (s5d / 冠军))
        :ARG1 (s5e / and
            :op1 (s5f / 专访
                :mod (s5g / 特别)
                :place (s5h / 内页
                    :part-of (s5i / magazine
                        :name (s5j / name :op1 "美丽佳人"))))
            :op2 (s5k / 汽车
                :quant 1
                :unit (s5l / 辆)
                :mod (s5m / date-entity :year 2013)
                :mod (s5n / product
                    :name (s5o / name :op1 "Lexus" :op2 "GS")))
            :op3 (s5p / and
                :op1 (s5q / 科技)
                :op2 (s5r / 设备)
                :quant (s5s / monetary-quantity :quant 50000 :unit (s5t / 美元))
                :ARG1-of (s5u / 提供-01
                    :ARG0 (s5v / company
                        :name (s5w / name :op1 "惠普公司"))
                    :aspect performance))
            :op4 (s5x / 创业金
                :quant (s5y / monetary-quantity :quant 100000 :unit (s5z / 美元))
                :ARG1-of (s5aa / 提供-01
                    :ARG0 (s5ab / company
                        :name (s5ac / name :op1 "欧莱雅"))
                    :aspect performance)))
        :mod (s5ad / 可)
        :aspect performance)
    :op2 (s5ae / 获得-01
        :ARG0 s5c
        :ARG1 (s5af / 机会
            :ARG1-of (s5ag / identity-91
                :ARG2 (s5ah / 销售-01
                    :ARG0 s5c
                    :ARG1 (s5ai / 成衣
                        :ARG1-of (s5aj / 设计-01
                            :ARG0 s5c
                            :aspect performance))
                    :place (s5ak / company
                        :name (s5al / name :op1 "罗德与泰勒"))
                    :aspect performance)
                :aspect state))
        :aspect performance))

# ::snt 6
# sentence level graph:
(s6a / 得到-01
    :ARG0 (s6b / 模特儿
        :ARG0-of (s6c / 胜出-01
            :companion (s6d / 设计师
                :mod (s6e / 冠军))
            :aspect performance))
    :ARG1 (s6f / and
        :op1 (s6g / 机会
            :ARG1-of (s6h / identity-91
                :ARG2 (s6i / 刊登-01
                    :ARG1 (s6j / magazine
                        :name (s6k / name :op1 "美丽佳人"))
                    :aspect performance)
                :aspect state))
        :op2 (s6l / monetary-quantity :quant 25000 :unit (s6m / 美元)
            :ARG1-of (s6n / 提供-01
                :ARG0 (s6o / company
                    :name (s6p / name :op1 "欧莱雅"))
                :aspect performance)))
    :mod (s6q / 并)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / consecutive
    :op1 (s7b / 来到-01
        :ARG0 (s7c / 设计师
            :quant 16
            :unit (s7d / 位))
        :ARG1 (s7e / city
            :name (s7f / name :op1 "纽约"))
        :aspect performance)
    :op2 (s7g / 告知-01
        :ARG2 s7c
        :ARG1 (s7h / identity-91
            :ARG1 (s7i / 本季)
            :ARG2 (s7j / 赛季
                :mod (s7k / 团体))
            :aspect state)
        :aspect performance)
    :op3 (s7l / 分为-01
        :ARG0 (s7m / 节目组)
        :ARG1 s7c
        :ARG2 (s7n / 队
            :quant 2)
        :temporal (s7o / 事先)
        :mod (s7p / 并)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / 为-02
    :ARG0 (s8b / city
        :name (s8c / name :op1 "纽约"))
    :ARG1 (s8d / 灵感)
    :purpose (s8e / 设计-01
        :ARG0 (s8f / 设计师
            :mod (s8g / 每位))
        :ARG1 (s8h / 时装
            :quant 1
            :unit (s8i / 款)
            :ARG0-of (s8j / 代表-01
                :ARG1 (s8k / 风格
                    :mod (s8l / 设计)
                    :possessor s8f)
                :aspect state))
        :temporal (s8m / 挑战
            :mod (s8n / 本次))
        :aspect performance)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / exist-91
        :ARG1 (s9c / 设计师
            :mod (s9d / 每队))
        :ARG2 (s9e / and
            :op1 (s9f / 预算
                :quant (s9g / monetary-quantity :quant 1000 :unit (s9h / 美元)))
            :op2 (s9i / 时间
                :quant 1
                :unit (s9j / 天)
                :purpose (s9k / 完成-01
                    :ARG0 s9c
                    :ARG1 (s9l / 作品)
                    :aspect performance)))
        :aspect state)
    :op2 (s9m / 获得-01
        :ARG0 (s9n / 者
            :ARG0-of (s9o / 优胜-01
                :aspect performance))
        :ARG1 (s9p / 豁免权
            :mod (s9q / 淘汰)
            :possessor (s9r / 挑战
                :mod (s9s / 下一场)))
        :aspect performance))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 设计-01
        :ARG0 (s10c / 设计师
            :mod (s10d / 每队))
        :ARG1 (s10e / 制服
            :quant 5
            :unit (s10f / 款)
            :mod (s10g / 工作))
        :affectee (s10h / 俱乐部
            :mod (s10i / 乒乓)
            :mod (s10j / 社交)
            :ARG1-of (s10k / 创办-01
                :ARG0 (s10l / individual-person
                    :name (s10m / name :op1 "苏珊·莎朗顿")
                    :ARG1-of (s10n / identity-91
                        :ARG2 (s10o / 演员
                            :mod (s10p / 知名))))
                :aspect performance))
        :aspect performance)
    :op2 (s10q / 包含-01
        :ARG0 s10e
        :ARG1 (s10r / and
            :op1 (s10s / 服
                :mod (s10t / 侍应)
                :mod (s10u / and
                    :op1 (s10v / 男)
                    :op2 (s10w / 女)))
            :op3 (s10x / 服
                :mod (s10y / 球童)))
        :aspect state)
    :op3 (s10z / 采用-01
        :ARG0 (s10aa / 挑战
            :mod (s10ab / 本次))
        :ARG1 (s10ac / and
            :op1 (s10ad / 女模特儿
                :quant 3
                :unit (s10ae / 名))
            :op2 (s10af / 男模特儿
                :quant 2
                :unit (s10ag / 名)))
        :mod (s10ah / 并)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / exist-91
        :ARG1 (s11c / 设计师
            :mod (s11d / 每队))
        :ARG2 (s11e / and
            :op1 (s11f / 预算
                :quant (s11g / monetary-quantity :quant 500 :unit (s11h / 美元)))
            :op2 (s11i / 时间
                :quant 1
                :unit (s11j / 天)
                :purpose (s11k / 完成-01
                    :ARG0 s11c
                    :ARG1 (s11l / 作品)
                    :aspect performance)))
        :aspect state)
    :op2 (s11m / 获得-01
        :ARG0 (s11n / 者
            :ARG0-of (s11o / 优胜-01
                :aspect performance))
        :ARG1 (s11p / 豁免权
            :mod (s11q / 淘汰)
            :possessor (s11r / 挑战
                :mod (s11s / 下一场)))
        :mod (s11t / 不仅)
        :aspect performance)
    :op3 (s11u / 作为-01
        :ARG1 (s11v / 设计
            :mod (s11w / 优胜)
            :possessor (s11x / thing :refer-person 3rd :refer-number singular))
        :ARG2 (s11y / 制服
            :mod (s11z / 工作)
            :possessor (s11aa / company
                :name (s11ab / name :op1 "SPiN")))
        :mod (s11ac / 并)
        :aspect performance))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 设计-01
        :ARG0 (s12c / 设计师
            :quant 2
            :unit (s12d / 队))
        :ARG1 (s12e / 礼服
            :quant 2
            :unit (s12f / 款)
            :purpose (s12g / 宣传-01
                :ARG1 (s12h / 品牌
                    :mod (s12i / 香水)
                    :possessor s12j
                    :ARG1-of (s12k / identity-91
                        :ARG2 (s12l / product
                            :name (s12m / name :op1 "「" :op2 "Surprise" :op3 "」"))
                        :aspect state))
                :aspect activity))
        :affectee (s12j / individual-person
            :name (s12n / name :op1 "海蒂" :op2 "·" :op3 "克隆"))
        :aspect performance)
    :op2 (s12o / 设计-01
        :ARG0 (s12p / 设计师
            :mod (s12q / 每队))
        :ARG1 (s12r / and
            :op1 (s12s / 礼服
                :quant 4
                :unit (s12t / 款)
                :purpose (s12u / 拍摄-01
                    :ARG1 (s12v / 电视广告)
                    :aspect performance))
            :op2 (s12w / 礼服
                :quant 2
                :unit (s12x / 款)
                :purpose (s12y / 出席-01
                    :ARG1 (s12z / 发布会
                        :mod (s12aa / 香水))
                    :aspect performance)))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / exist-91
        :ARG1 (s13c / 设计师
            :mod (s13d / 每队))
        :ARG2 (s13e / and
            :op1 (s13f / 预算
                :quant (s13g / monetary-quantity :quant 1200 :unit (s13h / 美元)))
            :op2 (s13i / 时间
                :quant 1
                :unit (s13j / 天)
                :purpose (s13k / 完成-01
                    :ARG0 s13c
                    :ARG1 (s13l / 作品)
                    :aspect performance)))
        :aspect state)
    :op2 (s13m / 获得-01
        :ARG0 (s13n / 设计师
            :quant 2
            :unit (s13o / 位)
            :mod (s13p / 优胜))
        :ARG1 (s13q / 豁免权
            :mod (s13r / 淘汰)
            :possessor (s13s / 挑战
                :mod (s13t / 下一场)))
        :mod (s13u / 不仅)
        :aspect performance)
    :op3 (s13v / 穿-01
        :ARG0 (s13w / individual-person
            :name (s13x / name :op1 "海迪"))
        :ARG1 (s13y / 设计
            :quant 2
            :unit (s13z / 款)
            :mod (s13aa / 优胜))
        :purpose (s13ab / and
            :op1 (s13ac / 拍摄-01
                :ARG1 (s13ad / 电视广告)
                :aspect performance)
            :op2 (s13ae / 出席-01
                :ARG1 (s13af / 发布会
                    :mod (s13ag / 香水))
                :aspect performance))
        :mod (s13ah / 分别)
        :mod (s13ai / 并)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 设计-01
    :ARG0 (s14b / 设计师
        :mod (s14c / 每队))
    :ARG1 (s14d / 系列
        :quant 1
        :unit (s14e / 个)
        :ARG0-of (s14f / 包含-01
            :ARG1 (s14g / 设计
                :quant 6
                :unit (s14h / 款))
            :aspect state))
    :manner (s14i / 作为-01
        :ARG1 (s14j / 素材
            :mod (s14k / and
                :op1 (s14l / 花)
                :op2 (s14m / 五金)))
        :ARG2 (s14n / 材料
            :possessor (s14o / 挑战
                :mod (s14p / 本次)))
        :aspect performance)
    :aspect performance)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / exist-91
        :ARG1 (s15c / 设计师
            :mod (s15d / 每队))
        :ARG2 (s15e / and
            :op1 (s15f / 预算
                :quant (s15g / monetary-quantity :quant 2500 :unit (s15h / 美元)))
            :op2 (s15i / 时间
                :quant 2
                :unit (s15j / 天)
                :purpose (s15k / 完成-01
                    :ARG0 s15c
                    :ARG1 (s15l / 作品)
                    :aspect performance)))
        :aspect state)
    :op2 (s15m / 获得-01
        :ARG0 (s15n / 者
            :ARG0-of (s15o / 优胜-01
                :aspect performance))
        :ARG1 (s15p / 豁免权
            :mod (s15q / 淘汰)
            :possessor (s15r / 挑战
                :mod (s15s / 下一场)))
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / have-reason-91
    :ARG1 (s16b / consecutive
        :op1 (s16c / 选择-01
            :ARG0 (s16d / 设计师
                :possessor (s16e / social-group
                    :name (s16f / name :op1 "梦之队")))
            :ARG1 (s16g / 队员
                :quant 2
                :unit (s16h / 名)
                :part-of (s16i / social-group
                    :name (s16j / name :op1 "保持真我队"))
                :ARG0-of (s16k / 加入-01
                    :ARG1 s16e
                    :aspect performance))
            :mod (s16l / 可)
            :aspect performance)
        :op2 (s16m / 选择-01
            :ARG0 s16e
            :ARG1 (s16n / and
                :op1 (s16o / individual-person
                    :name (s16p / name :op1 "Layana"))
                :op2 (s16q / individual-person
                    :name (s16r / name :op1 "Stanley")))
            :aspect performance))
    :ARG2 (s16s / 不均-01
        :ARG0 (s16t / 人数
            :possessor (s16u / 队
                :quant 2))
        :aspect state)
    :aspect state)

# ::snt 17
# sentence level graph:
(s17a / consecutive
    :op1 (s17b / 选择-01
        :ARG0 (s17c / 队
            :mod (s17d / 同样)
            :name (s17e / name :op1 "保持真我队"))
        :ARG1 (s17f / 队员
            :quant 1
            :unit (s17g / 名)
            :part-of (s17h / social-group
                :name (s17i / name :op1 "梦之队"))
            :ARG0-of (s17j / 加入-01
                :ARG1 s17c
                :aspect performance))
        :mod (s17k / 并)
        :mod (s17l / 可)
        :aspect performance)
    :op2 (s17m / 选择-01
        :ARG0 (s17n / person :refer-person 3rd :refer-number plural)
        :ARG1 (s17o / individual-person
            :name (s17p / name :op1 "Michelle"))
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / 设计-01
    :ARG0 (s18b / 设计师
        :mod (s18c / 每队))
    :ARG1 (s18d / 礼裙
        :quant 1
        :unit (s18e / 款)
        :mod (s18f / 晚会
            :mod (s18g / 毕业)))
    :manner (s18h / 作为-01
        :ARG1 (s18i / 胶带)
        :ARG2 (s18j / 材料
            :possessor (s18k / 挑战
                :mod (s18l / 本次)))
        :aspect performance)
    :temporal (s18m / 后
        :op1 (s18n / 选择-01
            :ARG0 (s18o / 设计师
                :mod (s18p / 十强)
                :ARG1-of (s18q / 剩下-01
                    :aspect state))
            :ARG1 (s18r / 拍档
                :possessor s18o)
            :mod (s18s / 重新)
            :aspect performance))
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / exist-91
        :ARG1 (s19c / 设计师
            :temporal (s19d / 挑战
                :mod (s19e / 本次)))
        :ARG2 (s19f / 时间
            :quant (s19g / 不足-01
                :ARG1 (s19h / temporal-quantity :quant 1 :unit (s19i / 天))
                :aspect state)
            :purpose (s19j / 完成-01
                :ARG0 s19c
                :ARG1 (s19k / 作品)
                :aspect performance))
        :aspect state)
    :op2 (s19l / 前往-01
        :ARG0 s19c
        :ARG1 (s19m / 晚会
            :mod (s19n / 毕业)
            :place (s19o / 学校
                :mod (s19p / 某)))
        :temporal (s19q / 晚上)
        :mod (s19r / 更)
        :purpose (s19s / 展示-01
            :ARG0 s19c
            :ARG1 (s19t / 设计
                :possessor s19c)
            :recipient (s19u / 高中生)
            :aspect performance)
        :aspect performance)
    :op3 (s19v / 投选-01
        :ARG0 s19u
        :ARG1 (s19w / 设计
            :mod (s19x / 心爱)
            :possessor s19u)
        :manner (s19y / 方式
            :ARG1-of (s19z / identity-91
                :ARG2 (s19aa / 投票-01
                    :aspect activity)
                :aspect state))
        :mod (s19ab / 并)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / 获得-01
    :ARG0 (s20b / 者
        :ARG0-of (s20c / 优胜-01
            :aspect performance)
        :possessor (s20d / 挑战
            :mod (s20e / 本次)))
    :ARG1 (s20f / 豁免权
        :mod (s20g / 淘汰)
        :possessor (s20h / 挑战
            :quant 1
            :unit (s20i / 个)
            :mod (s20j / 下一场)
            :mod (s20k / 最后)
            :part-of (s20l / 本季)))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / consecutive
    :op1 (s21b / 设计-01
        :ARG0 (s21c / 设计师
            :mod (s21d / 每队)
            :part (s21e / 队
                :quant 1
                :part (s21f / 人
                    :quant 2)))
        :ARG1 (s21g / 布料
            :mod (s21h / 花纹))
        :instrument (s21i / 软件
            :mod (s21j / 设计
                :ARG1 (s21k / 布料))
            :ARG1-of (s21l / 提供-01
                :ARG0 (s21m / company
                    :name (s21n / name :op1 "惠普公司"))
                :aspect performance))
        :manner (s21o / 为-02
            :ARG0 (s21p / building
                :name (s21q / name :op1 "所罗门·R·古根汉美术馆"))
            :ARG1 (s21r / 灵感)
            :aspect state)
        :aspect performance)
    :op2 (s21s / 设计-01
        :ARG0 s21c
        :ARG1 (s21t / and
            :op1 (s21u / 时装
                :quant 1
                :unit (s21v / 款)
                :mod (s21w / 前卫派))
            :op2 (s21x / 成衣
                :quant 1
                :unit (s21y / 款)))
        :instrument (s21z / 布料
            :possessor s21c)
        :mod (s21aa / 并)
        :aspect performance))

# ::snt 22
# sentence level graph:
(s22a / exist-91
    :ARG1 (s22b / 设计师
        :mod (s22c / 每队))
    :ARG2 (s22d / and
        :op1 (s22e / 预算
            :quant (s22f / monetary-quantity :quant 200 :unit (s22g / 美元))
            :purpose (s22h / 购买-01
                :ARG1 (s22i / 布料
                    :mod (s22j / 其他))
                :aspect performance))
        :op2 (s22k / 时间
            :quant 2
            :unit (s22l / 天)
            :purpose (s22m / 完成-01
                :ARG0 s22b
                :ARG1 (s22n / 作品)
                :aspect performance)))
    :mod (s22o / 并)
    :aspect state)

# ::snt 23
# sentence level graph:
(s23a / 获得-01
    :ARG0 (s23b / 者
        :ARG0-of (s23c / 优胜-01
            :aspect performance))
    :ARG1 (s23d / and
        :op1 (s23e / 计算机
            :quant 1
            :unit (s23f / 部)
            :mod (s23g / 笔记本))
        :op2 (s23h / monetary-quantity :quant 10000 :unit (s23i / 美元)
            :ARG1-of (s23j / 提供-01
                :ARG0 (s23k / company
                    :name (s23l / name :op1 "惠普公司"))
                :aspect performance)))
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24a / but-91
    :ARG1 (s24b / 告知-01
        :ARG2 (s24c / 设计师
            :mod (s24d / 五强)
            :ARG1-of (s24e / 剩下-01
                :aspect state))
        :ARG1 (s24f / 进行-04
            :ARG0 (s24g / 挑战
                :quant (s24h / 所有))
            :manner (s24i / 形式
                :mod (s24j / 队制))
            :temporal (s24k / 起
                :op1 (s24l / 挑战
                    :mod (s24m / 本次)))
            :polarity -
            :aspect state)
        :aspect performance)
    :ARG2 (s24n / have-reason-91
        :ARG1 (s24o / and
            :op1 (s24p / exist-91
                :ARG1 (s24q / 设计师
                    :temporal (s24r / 挑战
                        :mod (s24s / 其后)))
                :ARG2 (s24t / 助手
                    :mod (s24u / 缝纫)
                    :ARG0-of (s24v / 协助-02
                        :ARG1 s24q
                        :ARG2 (s24w / 完成-01
                            :ARG0 s24q
                            :ARG1 (s24x / 作品)
                            :aspect performance)
                        :aspect state))
                :aspect state)
            :op2 (s24y / identity-91
                :ARG1 s24t
                :ARG2 (s24z / 设计师
                    :ARG1-of (s24aa / 淘汰-01
                        :temporal (s24ab / 早前)
                        :aspect performance))
                :mod (s24ac / 却)
                :aspect state))
        :ARG2 (s24ad / identity-91
            :ARG1 (s24ae / 本季)
            :ARG2 (s24af / 赛季
                :mod (s24ag / 团体))
            :aspect state)
        :aspect state))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 设计-01
        :ARG0 (s25c / 设计师
            :temporal (s25d / 挑战
                :mod (s25e / 本次)))
        :ARG1 (s25f / 时装
            :quant 1
            :unit (s25g / 套)
            :mod (s25h / 封面
                :mod (s25i / 杂志)))
        :affectee (s25j / magazine
            :name (s25k / name :op1 "美丽佳人"))
        :aspect performance)
    :op2 (s25l / exist-91
        :ARG1 (s25m / 设计师
            :mod (s25n / 每位))
        :ARG2 (s25o / and
            :op1 (s25p / 预算
                :quant (s25q / monetary-quantity :quant 250 :unit (s25r / 美元)))
            :op2 (s25s / 时间
                :quant 1
                :unit (s25t / 天)
                :purpose (s25u / 完成-01
                    :ARG0 s25m
                    :ARG1 (s25v / 作品)
                    :aspect performance)))
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26b / 穿-01
        :ARG0 (s26c / individual-person
            :name (s26d / name :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26e / 设计
            :mod (s26f / 优胜))
        :aspect performance)
    :op2 (s26g / 刊载-01
        :ARG0 (s26h / 封面
            :part-of (s26i / 版
                :mod (s26j / 美国)
                :part-of (s26k / magazine
                    :name (s26l / name :op1 "美丽佳人"))
                :temporal (s26m / date-entity :year 2013 :month 5)))
        :ARG1 s26e
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / 前往-01
    :ARG0 (s27b / 设计师)
    :companion (s27c / 助手
        :mod (s27d / 缝纫)
        :possessor s27b)
    :ARG1 (s27e / 时尚之都
        :part-of (s27f / continent
            :name (s27g / name :op1 "欧洲"))
        :ARG1-of (s27h / identity-91
            :ARG2 (s27i / and
                :op1 (s27j / city
                    :name (s27k / name :op1 "伦敦"))
                :op2 (s27l / city
                    :name (s27m / name :op1 "巴黎"))
                :op3 (s27n / city
                    :name (s27o / name :op1 "柏林"))
                :op4 (s27p / city
                    :name (s27q / name :op1 "巴塞罗那")))
            :aspect state))
    :mod (s27r / 分别)
    :purpose (s27s / and
        :op1 (s27t / 汲取-01
            :ARG0 s27b
            :ARG1 (s27u / 灵感)
            :aspect performance)
        :op2 (s27v / 设计-01
            :ARG0 s27b
            :ARG1 (s27w / 时装
                :quant 1
                :unit (s27x / 款)
                :mod (s27y / 定制
                    :mod (s27z / 高级)))
            :aspect performance))
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 运用-01
        :ARG0 (s28c / individual-person
            :name (s28d / name :op1 "Michelle")
            :ARG1-of (s28e / 淘汰-01
                :mod (s28f / 险)
                :temporal (s28g / 挑战
                    :mod (s28h / 上场))
                :aspect performance))
        :ARG1 (s28i / 生死战
            :ARG1-of (s28j / 给予-01
                :ARG0 (s28k / 评审
                    :refer-number plural)
                :ARG1 (s28l / 机会
                    :ord (s28m / ordinal-entity :value 2)
                    :unit (s28n / 次))
                :ARG2 s28c
                :aspect performance))
        :temporal (s28o / 挑战
            :mod (s28p / 本次)
            :mod (s28q / 同样))
        :aspect performance)
    :op2 (s28r / 留在-01
        :ARG1 s28c
        :ARG2 (s28s / city
            :name (s28t / name :op1 "纽约市"))
        :purpose (s28u / 找寻-01
            :ARG0 s28c
            :ARG1 (s28v / 灵感)
            :aspect activity)
        :mod (s28w / 却)
        :aspect state))

# ::snt 29
# sentence level graph:
(s29a / exist-91
    :ARG1 (s29b / 设计师
        :mod (s29c / 每位))
    :ARG2 (s29d / and
        :op1 (s29e / 预算
            :quant (s29f / monetary-quantity :quant 1000 :unit (s29g / 美元)))
        :op2 (s29h / 时间
            :quant 2
            :unit (s29i / 天)
            :purpose (s29j / 完成-01
                :ARG0 s29b
                :ARG1 (s29k / 作品)
                :aspect performance)))
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / identity-91
        :ARG1 (s30c / 挑战
            :mod (s30d / 本次))
        :ARG2 (s30e / 挑战
            :quant 1
            :unit (s30f / 场)
            :mod (s30g / 最后)
            :part-of (s30h / 本季))
        :mod (s30i / 同样)
        :aspect state)
    :op2 (s30j / 选出-01
        :ARG0 (s30k / 评审
            :refer-number plural)
        :ARG1 (s30l / 设计师
            :ARG0-of (s30m / 晋身-00
                :ARG1 (s30n / 时装周)
                :aspect performance))
        :topic s30c
        :mod (s30o / 并)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 设计-01
        :ARG0 (s31c / 设计师
            :mod (s31d / 四强)
            :ARG1-of (s31e / 剩下-01
                :aspect state))
        :ARG1 (s31f / 系列
            :quant 1
            :unit (s31g / 个)
            :mod (s31h / 秋装)
            :ARG0-of (s31i / 包含-01
                :ARG1 (s31j / 设计
                    :quant 12
                    :unit (s31k / 款))
                :aspect state))
        :instrument (s31l / 预算
            :quant (s31m / monetary-quantity :quant 10000 :unit (s31n / 美元)))
        :temporal (s31o / 内
            :op1 (s31p / 月
                :quant 4
                :unit (s31q / 个)))
        :aspect performance)
    :op2 (s31r / and
        :op1 (s31s / 拜访-01
            :ARG0 (s31t / individual-person
                :name (s31u / name :op1 "提姆·冈恩"))
            :ARG1 s31c
            :aspect performance)
        :op2 (s31v / 指导-01
            :ARG0 s31t
            :ARG1 s31c
            :aspect performance)
        :temporal (s31w / 期间
            :op1 (s31x / 工作-01
                :aspect activity))
        :manner (s31y / 亲自)
        :mod (s31z / 并))
    :op3 (s31aa / 协助-02
        :ARG0 (s31ab / 助手
            :mod (s31ac / 缝纫))
        :ARG1 s31c
        :ARG2 (s31ad / 完成-01
            :ARG0 s31c
            :ARG1 (s31ae / 设计)
            :aspect performance)
        :temporal (s31af / 后
            :op1 (s31ag / 回到-01
                :ARG0 s31c
                :ARG1 (s31ah / city
                    :name (s31ai / name :op1 "纽约"))
                :aspect performance))
        :mod (s31aj / 并)
        :aspect state))

# ::snt 32
# sentence level graph:
(s32a / but-91
    :ARG1 (s32b / have-reason-91
        :ARG1 (s32c / and
            :op1 (s32d / 展示-01
                :ARG0 (s32e / 设计师
                    :mod (s32f / 四强))
                :ARG1 (s32g / 设计
                    :quant 3
                    :unit (s32h / 款)
                    :part-of (s32i / 系列
                        :possessor s32e))
                :recipient (s32j / 评审
                    :refer-number plural)
                :temporal (s32k / 后
                    :op1 (s32l / 回到-01
                        :ARG0 s32e
                        :ARG1 (s32m / city
                            :name (s32n / name :op1 "纽约"))
                        :aspect performance))
                :aspect performance)
            :op2 (s32o / 选出-01
                :ARG0 s32j
                :ARG1 (s32p / 设计师
                    :ARG0-of (s32q / 晋身-00
                        :ARG1 (s32r / 时装周)
                        :aspect performance))
                :mod (s32s / 并)
                :aspect performance))
        :ARG2 (s32t / 晋身-00
            :ARG0 (s32u / 人
                :quant 3
                :mod (s32v / 只))
            :ARG1 s32r
            :aspect performance)
        :aspect state))

# ::snt 33
# sentence level graph:
(s33a / consecutive
    :op1 (s33b / 继续-01
        :ARG0 (s33c / 设计师
            :mod (s33d / 三强))
        :ARG1 (s33e / 完成-01
            :ARG0 s33c
            :ARG1 (s33f / 工作
                :mod (s33g / 准备)
                :mod (s33h / 系列
                    :mod (s33i / 时装周)
                    :mod (s33j / 最后)))
            :instrument (s33k / 时间
                :ARG1-of (s33l / 剩下-01
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op2 (s33m / 试衣-00
        :ARG0 s33c
        :affectee (s33n / 模特儿)
        :aspect performance)
    :op3 (s33o / 讨论-01
        :ARG0 s33c
        :companion (s33p / 造型师)
        :ARG1 (s33q / 设计
            :mod (s33r / and
                :op1 (s33s / 发型)
                :op2 (s33t / 化妆)))
        :aspect performance)
    :op4 (s33u / 展示-01
        :ARG0 s33c
        :ARG1 (s33v / 系列
            :mod (s33w / 时装)
            :possessor s33c)
        :place (s33x / 时装周)
        :temporal (s33y / 最后)
        :aspect performance))

# ::snt 34
# sentence level graph:
(s34a / and
    :op1 (s34b / 点出-01
        :ARG0 (s34c / 评审
            :refer-number plural)
        :ARG1 (s34d / 优缺点
            :possessor (s34e / 系列
                :possessor s34c))
        :aspect performance)
    :op2 (s34f / 选出-01
        :ARG0 s34c
        :ARG1 (s34g / 冠军
            :mod (s34h / 本季))
        :medium s34b
        :mod (s34i / 并)
        :aspect performance)
    :temporal (s34j / 最后))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35b / identity-91
        :ARG1 (s35c / 本集)
        :ARG2 (s35d / 回顾-01
            :ARG1 (s35e / show
                :name (s35f / name :op1 "第十一季"))
            :aspect performance)
        :aspect state)
    :op2 (s35g / 回顾-01
        :ARG0 (s35h / 设计师
            :quant (s35i / 所有)
            :mod (s35j / show
                :name (s35k / name :op1 "第十一季")))
        :companion (s35l / 编辑
            :mod (s35m / 高级)
            :mod (s35n / 时尚)
            :ARG3-of (s35o / have-org-role-91
                :ARG2 (s35p / magazine
                    :name (s35q / name :op1 "美丽佳人"))))
        :ARG1 (s35r / 往事
            :mod (s35s / 本季))
        :manner (s35t / 一同)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1p)
               (document-creation-time :before s7a)
               (s7a :after s8a)
               (s8a :after s9a)
               (s9a :after s10a)
               (s10a :after s11a)
               (s11a :after s12a)
               (s12a :after s13a)
               (s13a :after s14a)
               (s14a :after s15a)
               (s15a :after s16a)
               (s16a :after s17a)
               (s17a :after s18a)
               (s18a :after s19a)
               (s19a :after s20a)
               (s20a :after s21a)
               (s21a :after s22a)
               (s22a :after s23a)
               (s23a :after s24b)
               (s24b :after s25a)
               (s25a :after s26a)
               (s26a :after s27a)
               (s27a :after s28a)
               (s28a :after s29a)
               (s29a :after s30a)
               (s30a :after s31a)
               (s31a :after s32a)
               (s32a :after s33a)
               (s33a :after s34a)
               (s34a :after s35a)
               (document-creation-time :overlap s2a)
               (document-creation-time :overlap s4e)
               (document-creation-time :overlap s5a)
               (document-creation-time :overlap s6a))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1p)
            (author :full-affirmative s2b)
            (author :full-affirmative s2g)
            (author :full-affirmative s2j)
            (author :full-affirmative s3b)
            (author :full-affirmative s3j)
            (author :full-affirmative s3u)
            (author :full-affirmative s3ad)
            (author :full-affirmative s4e)
            (author :full-affirmative s4c)
            (author :neutral-affirmative s5b)
            (author :full-affirmative s5ae)
            (author :full-affirmative s6a)
            (author :full-affirmative s7b)
            (author :full-affirmative s7g)
            (author :full-affirmative s7l)
            (author :full-affirmative s8a)
            (s8a :unspecified s8e)
            (author :full-affirmative s9b)
            (author :full-affirmative s9m)
            (author :full-affirmative s10b)
            (author :full-affirmative s10q)
            (author :full-affirmative s10z)
            (author :full-affirmative s11b)
            (author :full-affirmative s11m)
            (author :full-affirmative s11u)
            (author :full-affirmative s12b)
            (author :full-affirmative s12o)
            (author :full-affirmative s13b)
            (author :full-affirmative s13m)
            (author :full-affirmative s13v)
            (author :full-affirmative s14a)
            (author :full-affirmative s15b)
            (author :full-affirmative s15m)
            (author :neutral-affirmative s16c)
            (author :full-affirmative s16m)
            (author :neutral-affirmative s17b)
            (author :full-affirmative s17m)
            (author :full-affirmative s18a)
            (author :full-affirmative s19b)
            (author :full-affirmative s19l)
            (author :full-affirmative s19v)
            (author :full-affirmative s20a)
            (author :full-affirmative s21b)
            (author :full-affirmative s21s)
            (author :full-affirmative s22a)
            (author :full-affirmative s23a)
            (author :full-affirmative s24b)
            (author :full-negative s24f)
            (author :full-affirmative s24p)
            (author :full-affirmative s24y)
            (author :full-affirmative s25b)
            (author :full-affirmative s25l)
            (author :full-affirmative s26b)
            (author :full-affirmative s26g)
            (author :full-affirmative s27a)
            (author :full-affirmative s28b)
            (author :full-affirmative s28r)
            (author :full-affirmative s29a)
            (author :full-affirmative s30b)
            (author :full-affirmative s30j)
            (author :full-affirmative s31b)
            (author :full-affirmative s31s)
            (author :full-affirmative s31v)
            (author :full-affirmative s31aa)
            (author :full-affirmative s32d)
            (author :full-affirmative s32o)
            (author :full-affirmative s33b)
            (author :full-affirmative s33m)
            (author :full-affirmative s33o)
            (author :full-affirmative s33u)
            (author :full-affirmative s34b)
            (author :full-affirmative s34f)
            (author :full-affirmative s35b)
            (author :full-affirmative s35g))
    :coref ((s1s :same-entity s35e)
            (s2c :same-entity s3c)
            (s3c :same-entity s4b)
            (s4d :same-entity s7c)
            (s7c :same-entity s8f)
            (s8f :same-entity s9c)
            (s9c :same-entity s10c)
            (s10c :same-entity s11c)
            (s11c :same-entity s12p)
            (s12p :same-entity s13c)
            (s13c :same-entity s14b)
            (s14b :same-entity s15c)
            (s16f :same-entity s17h)
            (s16j :same-entity s17c)
            (s25m :same-entity s27b)
            (s31c :same-entity s32e)
            (s30k :same-entity s32j)
            (s32j :same-entity s34c)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1b / identity-91
        :ARG1 (s1c / show
            :name (s1d / name :op1 "天桥" :op2 "骄子" :op3 "第十一季"))
        :ARG2 (s1e / 节目
            :quant 1
            :unit (s1f / 个)
            :mod (s1g / 实境)
            :mod (s1h / 竞赛)
            :topic (s1i / 设计-01
                :ARG1 (s1j / 时装)
                :aspect state))
        :aspect state)
    :op2 (s1k / 首播-01
        :ARG0 (s1l / country
            :name (s1m / name :op1 "美国"))
        :ARG1 s1c
        :temporal (s1n / date-entity :year 2013 :month 1 :day 24)
        :aspect performance))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2b / 有别于-00
        :ARG0 (s2c / 本季)
        :ARG1 (s2d / 季
            :mod (s2e / 以往)
            :quant (s2f / 各))
        :aspect state)
    :op2 (s2g / identity-91
        :ARG1 s2c
        :ARG2 (s2h / 赛季
            :mod (s2i / 团体))
        :aspect state)
    :op3 (s2j / 进行-04
        :ARG0 (s2k / 挑战赛
            :quant (s2l / 所有))
        :manner (s2m / 形式
            :mod (s2n / 队制))
        :mod (s2o / 都)
        :aspect process))

# ::snt 3
# sentence level graph:
(s3a / and
    :op1 (s3b / identity-91
        :ARG1 (s3c / 主持人
            :possessor (s3d / 本季))
        :ARG2 (s3e / individual-person
            :name (s3f / name :op1 "海蒂·克隆")
            :ARG1-of (s3g / identity-91
                :ARG2 (s3h / 名模
                    :mod (s3i / 超级))))
        :mod (s3j / 同样)
        :aspect state)
    :op2 (s3k / 担任-01
        :ARG0 (s3l / person :refer-person 3rd :refer-number singular)
        :ARG1 (s3m / 评审
            :mod (s3n / 常座))
        :companion (s3o / 总监
            :mod (s3p / 专栏
                :mod (s3q / 时尚))
            :ARG3-of (s3r / have-org-role-91
                :ARG2 (s3s / magazine
                    :name (s3t / name :op1 "美丽" :op2 "佳人" :op3 "杂志"))))
        :aspect state)
    :op3 (s3u / 取代-01
        :ARG0 (s3v / 设计师)
        :ARG1 (s3w / individual-person
            :name (s3x / name :op1 "迈可·寇斯"))
        :place (s3y / 位置
            :part (s3z / 评审
                :mod (s3a2 / 常座)))
        :temporal (s3b2 / 起
            :op1 s3d)
        :aspect performance)
    :op4 (s3c2 / identity-91
        :ARG1 (s3d2 / individual-person
            :name (s3e2 / name :op1 "提姆·冈恩"))
        :ARG2 (s3f2 / 顾问
            :mod (s3g2 / 指导)
            :possessor s3v)
        :mod (s3h2 / 却)
        :aspect state))

# ::snt 4
# sentence level graph:
(s4a / exist-91
    :ARG1 (s4b / 本季)
    :ARG2 (s4c / 设计师
        :quant 16
        :unit (s4d / 位)
        :ARG0-of (s4e / 争取-01
            :ARG1 (s4f / 头衔
                :possessor (s4g / 冠军))
            :aspect process))
    :aspect state)

# ::snt 5
# sentence level graph:
(s5a / and
    :op1 (s5b / 得到-01
        :ARG0 (s5c / 设计师
            :mod (s5d / 冠军))
        :ARG1 (s5e / and
            :op1 (s5f / 专访
                :mod (s5g / 特别)
                :place (s5h / 内页
                    :part-of (s5i / magazine
                        :name (s5j / name :op1 "美丽佳人"))))
            :op2 (s5k / 汽车
                :quant 1
                :unit (s5l / 辆)
                :mod (s5m / car-make
                    :name (s5n / name :op1 "Lexus" :op2 "GS"))
                :mod (s5o / 型
                    :mod (s5p / date-entity :year 2013)))
            :op3 (s5q / and
                :op1 (s5r / 科技)
                :op2 (s5s / 设备)
                :ARG1-of (s5t / 提供-01
                    :ARG0 (s5u / company
                        :name (s5v / name :op1 "惠普公司")))
                :quant (s5w / monetary-quantity
                    :quant 50000
                    :unit (s5x / 美元)))
            :op4 (s5y / 创业金
                :quant (s5z / monetary-quantity
                    :quant 100000
                    :unit (s5a2 / 美元))
                :ARG1-of (s5b2 / 提供-01
                    :ARG0 (s5c2 / company
                        :name (s5d2 / name :op1 "欧莱雅")))))
        :aspect state)
    :op2 (s5e2 / 获得-01
        :ARG0 s5c
        :ARG1 (s5f2 / 机会
            :ARG1-of (s5g2 / identity-91
                :ARG2 (s5h2 / 销售-01
                    :place (s5i2 / company
                        :name (s5j2 / name :op1 "罗德与泰勒"))
                    :ARG1 (s5k2 / 成衣
                        :ARG1-of (s5l2 / 设计-01
                            :ARG0 s5c)))))
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / 得到-01
    :ARG0 (s6b / 模特儿
        :ARG0-of (s6c / 胜出-01
            :companion (s6d / 设计师
                :mod (s6e / 冠军))))
    :ARG1 (s6f / and
        :op1 (s6g / 机会
            :ARG1-of (s6h / identity-91
                :ARG2 (s6i / 刊登-01
                    :ARG1 (s6j / magazine
                        :name (s6k / name :op1 "美丽佳人")))))
        :op2 (s6l / monetary-quantity
            :quant 25000
            :unit (s6m / 美元)
            :ARG1-of (s6n / 提供-01
                :ARG0 (s6o / company
                    :name (s6p / name :op1 "欧莱雅")))))
    :mod (s6q / 并)
    :aspect state)

# ::snt 7
# sentence level graph:
(s7a / consecutive
    :op1 (s7b / 来到-01
        :ARG0 (s7c / 设计师
            :quant 16
            :unit (s7d / 位))
        :ARG1 (s7e / city
            :name (s7f / name :op1 "纽约"))
        :aspect performance)
    :op2 (s7g / 告知-01
        :ARG1 (s7h / identity-91
            :ARG1 (s7i / 本季)
            :ARG2 (s7j / 赛季
                :mod (s7k / 团体))
            :quote s7g
            :aspect state)
        :ARG2 s7c
        :mod (s7l / 并)
        :aspect performance)
    :op3 (s7m / 分为-01
        :ARG0 (s7n / 节目组)
        :ARG1 s7c
        :ARG2 (s7o / 队
            :quant 2)
        :temporal (s7p / 事先)
        :mod (s7q / 并)
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / 为-02
    :ARG0 (s8b / 设计师
        :mod (s8c / 每位))
    :ARG1 (s8d / 灵感)
    :ARG2 (s8e / city
        :name (s8f / name :op1 "纽约"))
    :temporal (s8g / 挑战
        :mod (s8h / 本次))
    :purpose (s8i / 设计-01
        :ARG0 s8b
        :ARG1 (s8j / 时装
            :quant 1
            :unit (s8k / 款)
            :ARG0-of (s8l / 代表-01
                :ARG1 (s8m / 风格
                    :mod (s8n / 设计)
                    :possessor s8b)))
        :aspect performance)
    :aspect state)

# ::snt 9
# sentence level graph:
(s9a / and
    :op1 (s9b / exist-91
        :ARG1 (s9c / 设计师
            :mod (s9d / 每队))
        :ARG2 (s9e / and
            :op1 (s9f / 预算
                :quant (s9g / monetary-quantity
                    :quant 1000
                    :unit (s9h / 美元)))
            :op2 (s9i / 时间
                :quant 1
                :unit (s9j / 天)
                :purpose (s9k / 完成-01
                    :ARG0 s9c
                    :ARG1 (s9l / 作品)
                    :aspect performance)))
        :aspect state)
    :op2 (s9m / 获得-01
        :ARG0 (s9n / 者
            :ARG0-of (s9o / 胜-01))
        :ARG1 (s9p / 豁免权
            :topic (s9q / 淘汰-01)
            :part-of (s9r / 挑战
                :mod (s9s / 下一场)))
        :aspect state))

# ::snt 10
# sentence level graph:
(s10a / and
    :op1 (s10b / 设计-01
        :ARG0 (s10c / 设计师
            :mod (s10d / 每队))
        :ARG1 (s10e / 制服
            :quant 5
            :unit (s10f / 款)
            :mod (s10g / 工作))
        :affectee (s10h / 俱乐部
            :mod (s10i / 乒乓)
            :mod (s10j / 社交)
            :ARG1-of (s10k / 创办-01
                :ARG0 (s10l / individual-person
                    :name (s10m / name :op1 "苏珊·莎朗顿")
                    :ARG1-of (s10n / identity-91
                        :ARG2 (s10o / 演员
                            :mod (s10p / 知名))))
                :aspect performance))
        :aspect performance)
    :op2 (s10q / 包含-01
        :ARG0 s10e
        :ARG1 (s10r / and
            :op1 (s10s / 服
                :mod (s10t / 侍应)
                :mod (s10u / and
                    :op1 (s10v / 男)
                    :op2 (s10w / 女)))
            :op2 (s10x / 服
                :mod (s10y / 球童)))
        :aspect state)
    :op3 (s10z / 采用-01
        :ARG0 (s10a2 / 挑战
            :mod (s10b2 / 本次))
        :ARG1 (s10c2 / and
            :op1 (s10d2 / 模特儿
                :mod (s10e2 / 女)
                :quant 3
                :unit (s10f2 / 名))
            :op2 (s10g2 / 模特儿
                :mod (s10h2 / 男)
                :quant 2
                :unit (s10i2 / 名)))
        :mod (s10j2 / 并)
        :aspect state))

# ::snt 11
# sentence level graph:
(s11a / and
    :op1 (s11b / exist-91
        :ARG1 (s11c / 设计师
            :mod (s11d / 每队))
        :ARG2 (s11e / and
            :op1 (s11f / 预算
                :quant (s11g / monetary-quantity
                    :quant 500
                    :unit (s11h / 美元)))
            :op2 (s11i / 时间
                :quant 1
                :unit (s11j / 天)
                :purpose (s11k / 完成-01
                    :ARG0 s11c
                    :ARG1 (s11l / 作品)
                    :aspect performance)))
        :aspect state)
    :op2 (s11m / 获得-01
        :ARG0 (s11n / 者
            :ARG0-of (s11o / 胜-01))
        :ARG1 (s11p / 豁免权
            :topic (s11q / 淘汰-01)
            :part-of (s11r / 挑战
                :mod (s11s / 下一场)))
        :mod (s11t / 不仅)
        :aspect state)
    :op3 (s11u / 作为-01
        :ARG1 (s11v / 设计
            :mod (s11w / 优胜)
            :possessor s11n)
        :ARG2 (s11x / 制服
            :mod (s11y / 工作)
            :possessor (s11z / company
                :name (s11a2 / name :op1 "SPiN")))
        :mod (s11b2 / 并)
        :aspect state))

# ::snt 12
# sentence level graph:
(s12a / and
    :op1 (s12b / 设计-01
        :ARG0 (s12c / 设计师
            :mod (s12d / 两队))
        :ARG1 (s12e / 礼服
            :quant 2
            :unit (s12f / 款)
            :purpose (s12g / 宣传-01
                :ARG1 (s12h / 品牌
                    :mod (s12i / 香水)
                    :possessor s12j
                    :ARG1-of (s12k / identity-91
                        :ARG2 (s12l / product
                            :name (s12m / name :op1 "Surprise"))))
                :aspect process))
        :affectee (s12j / individual-person
            :name (s12n / name :op1 "海蒂" :op2 "·" :op3 "克隆"))
        :aspect performance)
    :op2 (s12o / 设计-01
        :ARG0 (s12p / 设计师
            :mod (s12q / 每队))
        :ARG1 (s12r / and
            :op1 (s12s / 礼服
                :quant 4
                :unit (s12t / 款)
                :purpose (s12u / 拍摄-01
                    :ARG1 (s12v / 电视广告)
                    :aspect performance))
            :op2 (s12w / 礼服
                :quant 2
                :unit (s12x / 款)
                :purpose (s12y / 出席-01
                    :ARG1 (s12z / 发布会
                        :mod (s12a2 / 香水))
                    :aspect performance)))
        :aspect performance))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / exist-91
        :ARG1 (s13c / 设计师
            :mod (s13d / 每队))
        :ARG2 (s13e / and
            :op1 (s13f / 预算
                :quant (s13g / monetary-quantity
                    :quant 1200
                    :unit (s13h / 美元)))
            :op2 (s13i / 时间
                :quant 1
                :unit (s13j / 天)
                :purpose (s13k / 完成-01
                    :ARG0 s13c
                    :ARG1 (s13l / 作品)
                    :aspect performance)))
        :aspect state)
    :op2 (s13m / 获得-01
        :ARG0 (s13n / 设计师
            :quant 2
            :unit (s13o / 位)
            :ARG0-of (s13p / 胜-01))
        :ARG1 (s13q / 豁免权
            :topic (s13r / 淘汰-01)
            :part-of (s13s / 挑战
                :mod (s13t / 下一场)))
        :mod (s13u / 不仅)
        :aspect state)
    :op3 (s13v / 穿-01
        :ARG0 (s13w / individual-person
            :name (s13x / name :op1 "海迪"))
        :ARG1 (s13y / 设计
            :quant 2
            :unit (s13z / 款)
            :mod (s13a2 / 优胜))
        :purpose (s13b2 / and
            :op1 (s13c2 / 拍摄-01
                :ARG1 (s13d2 / 电视广告)
                :aspect performance)
            :op2 (s13e2 / 出席-01
                :ARG1 (s13f2 / 发布会
                    :mod (s13g2 / 香水))
                :aspect performance))
        :mod (s13h2 / 并)
        :mod (s13i2 / 分别)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 作为-01
    :ARG0 (s14b / 设计师
        :mod (s14c / 每队))
    :ARG1 (s14d / 素材
        :mod (s14e / and
            :op1 (s14f / 花)
            :op2 (s14g / 五金)))
    :ARG2 (s14h / 材料
        :part-of (s14i / 挑战
            :mod (s14j / 本次)))
    :purpose (s14k / 设计-01
        :ARG0 s14b
        :ARG1 (s14l / 系列
            :quant 1
            :unit (s14m / 个)
            :ARG0-of (s14n / 包含-01
                :ARG1 (s14o / 设计
                    :quant 6
                    :unit (s14p / 款))
                :aspect state))
        :aspect performance)
    :aspect state)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / exist-91
        :ARG1 (s15c / 设计师
            :mod (s15d / 每队))
        :ARG2 (s15e / and
            :op1 (s15f / 预算
                :quant (s15g / monetary-quantity
                    :quant 2500
                    :unit (s15h / 美元)))
            :op2 (s15i / 时间
                :quant 2
                :unit (s15j / 天)
                :purpose (s15k / 完成-01
                    :ARG0 s15c
                    :ARG1 (s15l / 作品)
                    :aspect performance)))
        :aspect state)
    :op2 (s15m / 获得-01
        :ARG0 (s15n / 者
            :ARG0-of (s15o / 胜-01))
        :ARG1 (s15p / 豁免权
            :topic (s15q / 淘汰-01)
            :part-of (s15r / 挑战
                :mod (s15s / 下一场)))
        :aspect state))

# ::snt 16
# sentence level graph:
(s16a / have-reason-91
    :ARG1 (s16b / consecutive
        :op1 (s16c / 选择-01
            :ARG0 (s16d / 设计师
                :part-of (s16e / social-group
                    :name (s16f / name :op1 "梦之队"))
                :temporal (s16g / 挑战
                    :mod (s16h / 本次)))
            :ARG1 (s16i / 加入-01
                :ARG0 (s16j / 队员
                    :quant 2
                    :unit (s16k / 名)
                    :part-of (s16l / social-group
                        :name (s16m / name :op1 "保持真我队")))
                :ARG1 s16e
                :aspect performance)
            :aspect performance)
        :op2 (s16n / 选择-01
            :ARG0 s16e
            :ARG1 (s16o / and
                :op1 (s16p / individual-person
                    :name (s16q / name :op1 "Layana"))
                :op2 (s16r / individual-person
                    :name (s16s / name :op1 "Stanley")))
            :aspect performance))
    :ARG2 (s16t / 均-01
        :polarity -
        :ARG1 (s16u / 人数
            :part-of (s16v / 队
                :quant 2))
        :aspect state))

# ::snt 17
# sentence level graph:
(s17a / consecutive
    :op1 (s17b / 选择-01
        :ARG0 (s17c / social-group
            :name (s17d / name :op1 "保持真我队"))
        :ARG1 (s17e / 加入-01
            :ARG0 (s17f / 队员
                :quant 1
                :unit (s17g / 名)
                :part-of (s17h / social-group
                    :name (s17i / name :op1 "梦之队")))
            :ARG1 s17c
            :aspect performance)
        :mod (s17j / 同样)
        :aspect performance)
    :op2 (s17k / 选择-01
        :ARG0 (s17l / person :refer-person 3rd :refer-number plural)
        :ARG1 (s17m / individual-person
            :name (s17n / name :op1 "Michelle"))
        :aspect performance))

# ::snt 18
# sentence level graph:
(s18a / 作为-01
    :ARG0 (s18b / 设计师
        :mod (s18c / 每队))
    :ARG1 (s18d / 胶带)
    :ARG2 (s18e / 材料
        :part-of (s18f / 挑战
            :mod (s18g / 本次)))
    :temporal (s18h / 后
        :op1 (s18i / 选择-01
            :ARG0 (s18j / 设计师
                :ARG1-of (s18k / 剩下-01)
                :mod (s18l / 十强))
            :ARG1 (s18m / 拍档
                :possessor s18j)
            :mod (s18n / 重新)
            :aspect performance))
    :purpose (s18o / 设计-01
        :ARG0 s18b
        :ARG1 (s18p / 礼裙
            :quant 1
            :unit (s18q / 款)
            :mod (s18r / 晚会
                :mod (s18s / 毕业)))
        :aspect performance)
    :aspect state)

# ::snt 19
# sentence level graph:
(s19a / and
    :op1 (s19b / exist-91
        :ARG1 (s19c / 设计师
            :temporal (s19d / 挑战
                :mod (s19e / 本次)))
        :ARG2 (s19f / 时间
            :ARG0-of (s19g / 不足-01
                :ARG1 (s19h / 天
                    :quant 1)
                :aspect state)
            :purpose (s19i / 完成-01
                :ARG0 s19c
                :ARG1 (s19j / 作品)
                :aspect performance))
        :aspect state)
    :op2 (s19k / 前往-01
        :ARG0 s19c
        :ARG1 (s19l / 晚会
            :mod (s19m / 毕业)
            :possessor (s19n / 学校
                :mod (s19o / 某)))
        :temporal (s19p / 晚上)
        :mod (s19q / 更)
        :purpose (s19r / 展示-01
            :ARG0 s19c
            :ARG1 (s19s / 设计
                :possessor s19c)
            :recipient (s19t / 高中生)
            :aspect performance)
        :aspect performance)
    :op3 (s19u / 投选-00
        :ARG0 s19t
        :ARG1 (s19v / 设计
            :mod (s19w / 心爱)
            :possessor s19t)
        :manner (s19x / 方式
            :ARG1-of (s19y / identity-91
                :ARG2 (s19z / 投票-01)))
        :mod (s19a2 / 并)
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20a / 获得-01
    :ARG0 (s20b / 者
        :ARG0-of (s20c / 胜-01
            :place (s20d / 挑战
                :mod (s20e / 本次))))
    :ARG1 (s20f / 豁免权
        :topic (s20g / 淘汰-01)
        :part-of (s20h / 挑战
            :quant 1
            :unit (s20i / 个)
            :mod (s20j / 下一场)
            :ARG1-of (s20k / have-degree-91
                :ARG2 (s20l / 后)
                :ARG3 (s20m / 最))
            :part-of (s20n / 本季)))
    :aspect state)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21b / identity-91
        :ARG1 (s21c / 设计师)
        :ARG2 (s21d / 队
            :quant 1
            :part (s21e / 人
                :quant 2))
        :aspect state)
    :op2 (s21f / 为-02
        :ARG0 (s21g / 设计师
            :mod (s21h / 每队))
        :ARG1 (s21i / 灵感)
        :ARG2 (s21j / museum
            :name (s21k / name :op1 "所罗门·R·古根汉美术馆"))
        :purpose (s21l / consecutive
            :op1 (s21m / 运用-01
                :ARG0 s21g
                :ARG1 (s21n / 软件
                    :topic (s21o / 设计-01
                        :ARG1 (s21p / 布料))
                    :ARG1-of (s21q / 提供-01
                        :ARG0 (s21r / company
                            :name (s21s / name :op1 "惠普公司"))))
                :purpose (s21t / 设计-01
                    :ARG0 s21g
                    :ARG1 (s21u / 布料
                        :mod (s21v / 花纹))
                    :aspect performance)
                :aspect performance)
            :op2 (s21w / 运用-01
                :ARG0 s21g
                :ARG1 (s21x / 布料
                    :possessor s21g)
                :purpose (s21y / 设计-01
                    :ARG0 s21g
                    :ARG1 (s21z / and
                        :op1 (s21a2 / 时装
                            :quant 1
                            :unit (s21b2 / 款)
                            :mod (s21c2 / 前卫派))
                        :op2 (s21d2 / 成衣
                            :quant 1
                            :unit (s21e2 / 款)))
                    :aspect performance)
                :mod (s21f2 / 并)
                :aspect performance))
        :aspect state))

# ::snt 22
# sentence level graph:
(s22a / exist-91
    :ARG1 (s22b / 设计师
        :mod (s22c / 每队))
    :ARG2 (s22d / and
        :op1 (s22e / 预算
            :quant (s22f / monetary-quantity
                :quant 200
                :unit (s22g / 美元))
            :purpose (s22h / 购买-01
                :ARG0 s22b
                :ARG1 (s22i / 布料
                    :mod (s22j / 其他))
                :aspect performance))
        :op2 (s22k / 时间
            :quant 2
            :unit (s22l / 天)
            :purpose (s22m / 完成-01
                :ARG0 s22b
                :ARG1 (s22n / 作品)
                :aspect performance)))
    :mod (s22o / 并)
    :aspect state)

# ::snt 23
# sentence level graph:
(s23a / 获得-01
    :ARG0 (s23b / 者
        :ARG0-of (s23c / 胜-01))
    :ARG1 (s23d / and
        :op1 (s23e / 计算机
            :quant 1
            :unit (s23f / 部)
            :mod (s23g / 笔记本))
        :op2 (s23h / monetary-quantity
            :quant 10000
            :unit (s23i / 美元)
            :ARG1-of (s23j / 提供-01
                :ARG0 (s23k / company
                    :name (s23l / name :op1 "惠普公司")))))
    :aspect state)

# ::snt 24
# sentence level graph:
(s24a / and
    :op1 (s24b / 告知-01
        :ARG1 (s24c / but-91
            :ARG1 (s24d / 进行-04
                :polarity -
                :ARG0 (s24e / 挑战
                    :quant (s24f / 所有))
                :manner (s24g / 形式
                    :mod (s24h / 队制))
                :temporal (s24i / 起
                    :op1 (s24j / 挑战
                        :mod (s24k / 本次)))
                :quote s24b
                :aspect process)
            :ARG2 (s24l / have-reason-91
                :ARG1 (s24m / exist-91
                    :ARG1 (s24n / 设计师)
                    :ARG2 (s24o / 助手
                        :mod (s24p / 缝纫)
                        :ARG0-of (s24q / 协助-02
                            :ARG1 s24n
                            :ARG2 (s24r / 完成-01
                                :ARG0 s24n
                                :ARG1 (s24s / 作品)
                                :aspect performance)
                            :aspect state))
                    :temporal (s24t / 挑战
                        :mod (s24u / 其后))
                    :quote s24b
                    :aspect state)
                :ARG2 (s24v / identity-91
                    :ARG1 (s24w / 本季)
                    :ARG2 (s24x / 赛季
                        :mod (s24y / 团体))
                    :quote s24b
                    :aspect state)))
        :ARG2 (s24z / 设计师
            :ARG1-of (s24a2 / 剩下-01)
            :mod (s24b2 / 五强))
        :aspect performance)
    :op2 (s24c2 / identity-91
        :ARG1 s24o
        :ARG2 (s24d2 / 设计师
            :ARG1-of (s24e2 / 淘汰-01
                :temporal (s24f2 / 早前)
                :aspect performance))
        :mod (s24g2 / 却)
        :aspect state))

# ::snt 25
# sentence level graph:
(s25a / and
    :op1 (s25b / 设计-01
        :ARG0 (s25c / 设计师
            :temporal (s25d / 挑战
                :mod (s25e / 本次)))
        :ARG1 (s25f / 时装
            :quant 1
            :unit (s25g / 套)
            :topic (s25h / 封面
                :part-of (s25i / 杂志)))
        :affectee (s25j / magazine
            :name (s25k / name :op1 "美丽佳人"))
        :aspect performance)
    :op2 (s25l / exist-91
        :ARG1 (s25m / 设计师
            :mod (s25n / 每位))
        :ARG2 (s25o / and
            :op1 (s25p / 预算
                :quant (s25q / monetary-quantity
                    :quant 250
                    :unit (s25r / 美元)))
            :op2 (s25s / 时间
                :quant 1
                :unit (s25t / 天)
                :purpose (s25u / 完成-01
                    :ARG0 s25m
                    :ARG1 (s25v / 作品)
                    :aspect performance)))
        :aspect state))

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26b / 穿-01
        :ARG0 (s26c / individual-person
            :name (s26d / name :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26e / 设计
            :mod (s26f / 优胜))
        :aspect performance)
    :op2 (s26g / 刊载-01
        :ARG0 (s26h / 封面
            :part-of (s26i / magazine
                :name (s26j / name :op1 "美丽佳人" :op2 "美国版")
                :mod (s26k / 号
                    :part-of (s26l / date-entity :year 2013 :month 5))))
        :ARG1 s26e
        :aspect performance))

# ::snt 27
# sentence level graph:
(s27a / 前往-01
    :ARG0 (s27b / 设计师)
    :companion (s27c / 助手
        :mod (s27d / 缝纫)
        :possessor s27b)
    :ARG1 (s27e / 时尚之都
        :part-of (s27f / continent
            :name (s27g / name :op1 "欧洲"))
        :ARG1-of (s27h / identity-91
            :ARG2 (s27i / and
                :op1 (s27j / city
                    :name (s27k / name :op1 "伦敦"))
                :op2 (s27l / city
                    :name (s27m / name :op1 "巴黎"))
                :op3 (s27n / city
                    :name (s27o / name :op1 "柏林"))
                :op4 (s27p / city
                    :name (s27q / name :op1 "巴塞罗那")))))
    :mod (s27r / 分别)
    :purpose (s27s / 汲取-01
        :ARG0 s27b
        :ARG1 (s27t / 灵感)
        :purpose (s27u / 设计-01
            :ARG0 s27b
            :ARG1 (s27v / 时装
                :quant 1
                :unit (s27w / 款)
                :mod (s27x / 定制
                    :mod (s27y / 高级)))
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 28
# sentence level graph:
(s28a / and
    :op1 (s28b / 运用-01
        :ARG0 (s28c / individual-person
            :name (s28d / name :op1 "Michelle")
            :ARG1-of (s28e / 淘汰-01
                :mod (s28f / 险)
                :place (s28g / 挑战
                    :mod (s28h / 上场))
                :aspect performance))
        :ARG1 (s28i / 生死战
            :ARG1-of (s28j / identity-91
                :ARG2 (s28k / 机会
                    :ord (s28l / ordinal-entity :value 2)
                    :unit (s28m / 次)
                    :ARG1-of (s28n / 给予-01
                        :ARG0 (s28o / 评审
                            :refer-number plural)
                        :ARG2 s28c
                        :aspect performance))))
        :temporal (s28p / 挑战
            :mod (s28q / 本次))
        :mod (s28r / 同样)
        :aspect performance)
    :op2 (s28s / 留在-01
        :ARG1 s28c
        :ARG2 (s28t / city
            :name (s28u / name :op1 "纽约市"))
        :purpose (s28v / 找寻-01
            :ARG0 s28c
            :ARG1 (s28w / 灵感)
            :aspect performance)
        :mod (s28x / 却)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / exist-91
    :ARG1 (s29b / 设计师
        :mod (s29c / 每位))
    :ARG2 (s29d / and
        :op1 (s29e / 预算
            :quant (s29f / monetary-quantity
                :quant 1000
                :unit (s29g / 美元)))
        :op2 (s29h / 时间
            :quant 2
            :unit (s29i / 天)
            :purpose (s29j / 完成-01
                :ARG0 s29b
                :ARG1 (s29k / 作品)
                :aspect performance)))
    :aspect state)

# ::snt 30
# sentence level graph:
(s30a / and
    :op1 (s30b / identity-91
        :ARG1 (s30c / 挑战
            :mod (s30d / 本次))
        :ARG2 (s30e / 挑战
            :quant 1
            :unit (s30f / 场)
            :ARG1-of (s30g / have-degree-91
                :ARG2 (s30h / 后)
                :ARG3 (s30i / 最))
            :part-of (s30j / 本季))
        :mod (s30k / 同样)
        :aspect state)
    :op2 (s30l / 选出-01
        :ARG0 (s30m / 评审
            :refer-number plural)
        :ARG1 (s30n / 设计师
            :ARG0-of (s30o / 晋身-00
                :ARG1 (s30p / 时装周)
                :aspect state))
        :topic s30c
        :mod (s30q / 并)
        :aspect performance))

# ::snt 31
# sentence level graph:
(s31a / and
    :op1 (s31b / 运用-01
        :ARG0 (s31c / 设计师
            :ARG1-of (s31d / 剩下-01)
            :mod (s31e / 四强))
        :ARG1 (s31f / 预算
            :quant (s31g / monetary-quantity
                :quant 10000
                :unit (s31h / 美元)))
        :temporal (s31i / 内
            :op1 (s31j / temporal-quantity
                :quant 4
                :unit (s31k / 个月)))
        :purpose (s31l / 设计-01
            :ARG0 s31c
            :ARG1 (s31m / 系列
                :quant 1
                :unit (s31n / 个)
                :mod (s31o / 秋装)
                :ARG0-of (s31p / 包含-01
                    :ARG1 (s31q / 设计
                        :quant 12
                        :unit (s31r / 款))
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op2 (s31s / and
        :op1 (s31t / 拜访-01
            :ARG0 (s31u / individual-person
                :name (s31v / name :op1 "提姆·冈恩"))
            :ARG1 s31c
            :manner (s31w / 亲自)
            :aspect performance)
        :op2 (s31x / 指导-02
            :ARG0 s31u
            :ARG1 s31c
            :aspect performance)
        :temporal (s31y / 期间
            :op1 (s31z / 工作-01
                :aspect process))
        :mod (s31a2 / 并))
    :op3 (s31b2 / exist-91
        :ARG1 (s31c2 / 设计师)
        :ARG2 (s31d2 / 助手
            :mod (s31e2 / 缝纫)
            :ARG0-of (s31f2 / 协助-02
                :ARG1 s31c2
                :ARG2 (s31g2 / 完成-01
                    :ARG0 s31c2
                    :ARG1 (s31h2 / 设计)
                    :aspect performance)
                :aspect state))
        :temporal (s31i2 / 后
            :op1 (s31j2 / 回到-01
                :ARG0 s31c2
                :ARG1 (s31k2 / city
                    :name (s31l2 / name :op1 "纽约"))
                :aspect performance))
        :mod (s31m2 / 并)
        :aspect state))

# ::snt 32
# sentence level graph:
(s32a / but-91
    :ARG1 (s32b / have-reason-91
        :ARG1 (s32c / and
            :op1 (s32d / 展示-01
                :ARG0 (s32e / 设计师
                    :mod (s32f / 四强))
                :ARG1 (s32g / 设计
                    :quant 3
                    :unit (s32h / 款)
                    :part-of (s32i / 系列
                        :possessor s32e))
                :recipient (s32j / 评审
                    :refer-number plural)
                :temporal (s32k / 后
                    :op1 (s32l / 回到-01
                        :ARG0 s32e
                        :ARG1 (s32m / city
                            :name (s32n / name :op1 "纽约"))
                        :aspect performance))
                :aspect performance)
            :op2 (s32o / 选出-01
                :ARG0 s32j
                :ARG1 (s32p / 设计师
                    :ARG0-of (s32q / 晋身-00
                        :ARG1 (s32r / 时装周)
                        :aspect state))
                :mod (s32s / 并)
                :aspect performance))
        :ARG2 (s32t / 晋身-00
            :ARG0 (s32u / 人
                :quant 3)
            :ARG1 s32r
            :mod (s32v / 只)
            :aspect state)))

# ::snt 33
# sentence level graph:
(s33a / consecutive
    :op1 (s33b / 继续-01
        :ARG0 (s33c / 设计师
            :mod (s33d / 三强))
        :ARG1 (s33e / 完成-01
            :ARG0 s33c
            :ARG1 (s33f / 工作
                :topic (s33g / 准备-01
                    :ARG1 (s33h / 系列
                        :mod (s33i / 最后)
                        :mod (s33j / 时装周))))
            :manner (s33k / 运用-01
                :ARG0 s33c
                :ARG1 (s33l / 时间
                    :ARG1-of (s33m / 剩下-01))
                :aspect process)
            :aspect process)
        :aspect process)
    :op2 (s33n / 试衣-01
        :ARG0 s33c
        :affectee (s33o / 模特儿)
        :aspect performance)
    :op3 (s33p / 讨论-01
        :ARG0 s33c
        :companion (s33q / 造型师)
        :ARG1 (s33r / 设计
            :topic (s33s / and
                :op1 (s33t / 发型)
                :op2 (s33u / 化妆)))
        :aspect performance)
    :op4 (s33v / 展示-01
        :ARG0 s33c
        :ARG1 (s33w / 系列
            :mod (s33x / 时装)
            :possessor s33c)
        :place (s33y / 时装周)
        :temporal (s33z / 最后)
        :aspect performance))

# ::snt 34
# sentence level graph:
(s34a / 选出-01
    :ARG0 (s34b / 评审
        :refer-number plural)
    :ARG1 (s34c / 冠军
        :part-of (s34d / 本季))
    :medium (s34e / 点出-00
        :ARG0 s34b
        :ARG1 (s34f / and
            :op1 (s34g / 优点)
            :op2 (s34h / 缺点)
            :part-of (s34i / 系列
                :possessor s34b))
        :aspect performance)
    :temporal (s34j / 最后)
    :mod (s34k / 并)
    :aspect performance)

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35b / identity-91
        :ARG1 (s35c / 本集)
        :ARG2 (s35d / 回顾-01
            :ARG1 (s35e / 季
                :ord (s35f / ordinal-entity :value 11))
            :aspect state)
        :aspect state)
    :op2 (s35g / 回顾-01
        :ARG0 (s35h / 设计师
            :quant (s35i / 所有)
            :part-of (s35j / 季
                :ord (s35k / ordinal-entity :value 11)))
        :ARG1 (s35l / 往事
            :part-of (s35m / 本季))
        :companion (s35n / 编辑
            :mod (s35o / 时尚)
            :mod (s35p / 高级)
            :ARG3-of (s35q / have-org-role-91
                :ARG2 (s35r / magazine
                    :name (s35s / name :op1 "美丽佳人"))))
        :manner (s35t / 一同)
        :aspect performance))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1k)
               (document-creation-time :overlap s2j)
               (document-creation-time :overlap s3k)
               (document-creation-time :overlap s4a)
               (document-creation-time :overlap s5b)
               (document-creation-time :overlap s6a)
               (s7b :before document-creation-time)
               (s7b :after s7g)
               (s7g :after s7m)
               (s7m :after s8i)
               (s8i :after s9k)
               (s9k :after s10b)
               (s10b :after s11k)
               (s11k :after s12b)
               (s12b :after s13k)
               (s13k :after s14k)
               (s14k :after s15k)
               (s15k :after s16c)
               (s16c :after s16n)
               (s16n :after s17b)
               (s17b :after s17k)
               (s17k :after s18o)
               (s18o :after s19k)
               (s19k :after s19r)
               (s19r :after s20a)
               (s20a :after s21l)
               (s21l :after s22m)
               (s22m :after s23a)
               (s23a :after s24b)
               (s24b :after s25b)
               (s25b :after s26b)
               (s26b :after s26g)
               (s26g :after s27a)
               (s27a :after s28b)
               (s28b :after s28s)
               (s28s :after s29j)
               (s29j :after s30l)
               (s30l :after s31b)
               (s31b :after s31t)
               (s31t :after s32d)
               (s32d :after s32o)
               (s32o :after s33b)
               (s33b :after s33n)
               (s33n :after s33p)
               (s33p :after s33v)
               (s33v :after s34a)
               (s34a :after s35g)
               (s32l :before s32d)
               (s31j2 :before s31b2))
    :modal ((root :modal author)
            (author :full-affirmative s1b)
            (author :full-affirmative s1k)
            (author :full-affirmative s2b)
            (author :full-affirmative s2g)
            (author :full-affirmative s2j)
            (author :full-affirmative s3b)
            (author :full-affirmative s3k)
            (author :full-affirmative s3u)
            (author :full-affirmative s3c2)
            (author :full-affirmative s4a)
            (author :neutral-affirmative s5b)
            (author :neutral-affirmative s5e2)
            (author :full-affirmative s6a)
            (author :full-affirmative s7b)
            (author :full-affirmative s7g)
            (s7g :full-affirmative s7h)
            (author :full-affirmative s7m)
            (author :full-affirmative s8a)
            (s8a :unspecified s8i)
            (author :full-affirmative s9b)
            (author :full-affirmative s9m)
            (author :full-affirmative s10b)
            (author :full-affirmative s10q)
            (author :full-affirmative s10z)
            (author :full-affirmative s11b)
            (author :full-affirmative s11m)
            (author :full-affirmative s11u)
            (author :full-affirmative s12b)
            (author :full-affirmative s12o)
            (author :full-affirmative s13b)
            (author :full-affirmative s13m)
            (author :full-affirmative s13v)
            (author :full-affirmative s14a)
            (s14a :unspecified s14k)
            (author :full-affirmative s15b)
            (author :full-affirmative s15m)
            (author :neutral-affirmative s16c)
            (author :full-affirmative s16n)
            (author :full-negative s16t)
            (author :neutral-affirmative s17b)
            (author :full-affirmative s17k)
            (author :full-affirmative s18a)
            (s18a :unspecified s18o)
            (author :full-affirmative s18i)
            (author :full-affirmative s19b)
            (author :full-affirmative s19k)
            (s19k :unspecified s19r)
            (author :full-affirmative s19u)
            (author :full-affirmative s20a)
            (author :full-affirmative s21b)
            (author :full-affirmative s21f)
            (s21f :unspecified s21l)
            (author :full-affirmative s22a)
            (author :full-affirmative s23a)
            (author :full-affirmative s24b)
            (s24b :full-negative s24d)
            (s24b :full-affirmative s24m)
            (s24b :full-affirmative s24v)
            (author :full-affirmative s24c2)
            (author :full-affirmative s25b)
            (author :full-affirmative s25l)
            (author :full-affirmative s26b)
            (author :full-affirmative s26g)
            (author :full-affirmative s27a)
            (s27a :unspecified s27s)
            (author :full-affirmative s28b)
            (author :full-affirmative s28s)
            (s28s :unspecified s28v)
            (author :full-affirmative s29a)
            (author :full-affirmative s30b)
            (author :full-affirmative s30l)
            (author :neutral-affirmative s30o)
            (author :full-affirmative s31b)
            (author :full-affirmative s31t)
            (author :full-affirmative s31x)
            (author :full-affirmative s31b2)
            (author :full-affirmative s32d)
            (author :full-affirmative s32o)
            (author :full-affirmative s32t)
            (author :full-affirmative s33b)
            (author :full-affirmative s33n)
            (author :full-affirmative s33p)
            (author :full-affirmative s33v)
            (author :full-affirmative s34a)
            (author :full-affirmative s35b)
            (author :full-affirmative s35g))
    :coref ((s2c :same-entity s3d)
            (s3d :same-entity s4b)
            (s4b :same-entity s7i)
            (s7i :same-entity s24w)
            (s3j :subset-of s3d)
            (s3e :same-entity s12j)
            (s12j :same-entity s13w)
            (s3d2 :same-entity s31u)
            (s5i :same-entity s6j)
            (s6j :same-entity s25j)
            (s25j :same-entity s35r)
            (s5u :same-entity s21r)
            (s21r :same-entity s23k)
            (s5c2 :same-entity s6o)
            (s16e :same-entity s17h)
            (s16l :same-entity s17c)
            (s17m :same-entity s28c)
            (s7e :same-entity s31k2)
            (s31k2 :same-entity s32m)
            (s24o :same-entity s31d2)
            (s30p :same-entity s32r)
            (s30p :same-entity s33y)))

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
  the gold has, you do not: 首播-01 :ARG0 show; 首播-01 :place country; show :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 季; 节目 :mod 竞赛-01; 竞赛-01; 竞赛-01 :aspect performance; 有关-01 :ARG0 节目; 有关-01; 有关-01 :ARG2 设计-01; 设计-01 :aspect performance ... (1 more)
  you have, the gold does not: and; and :op1 identity-91; name :op3 "第十一季"; 节目 :topic 设计-01; 设计-01 :aspect state; 节目 :mod 竞赛; 竞赛; and :op2 首播-01; 首播-01 :ARG0 country; 首播-01 :ARG1 show
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: and :op1 有别-01; 有别-01; 有别-01 :ARG0 本季; 有别-01 :ARG1 各季; 各季; 各季 :temporal 以往; 有别-01 :aspect state; 进行-04 :aspect performance
  you have, the gold does not: and :op1 有别于-00; 有别于-00; 有别于-00 :ARG0 本季; 有别于-00 :ARG1 季; 季; 季 :mod 以往; 季 :quant 各; 各; 有别于-00 :aspect state; identity-91 :aspect state; 进行-04 :aspect state
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: 担任-01 :ARG0 individual-person; name :op1 "美丽"; name :op2 "佳人"; name :op3 "杂志"; 担任-01 :aspect performance; 取代-01 :ARG1 person; person :name name; 取代-01 :ARG2 位置; identity-91 :ARG1 位置; identity-91 :ARG2 评审; identity-91; 指导-02 :ARG0 顾问; 指导-02; 指导-02 :ARG1 设计师 ... (3 more)
  you have, the gold does not: 担任-01 :ARG0 person; person :refer-person 3rd; person :refer-number singular; name :op1 "美丽佳人"; 担任-01 :aspect state; 取代-01 :ARG1 individual-person; 取代-01 :place 位置; 评审 :part 位置; 取代-01 :temporal 起; 起; 起 :op1 本季; 本季; individual-person; individual-person :name name ... (3 more)
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 争取-01 :ARG2 头衔; 头衔 :mod 冠军; 争取-01 :aspect performance; 争取-01 :temporal 本季
  you have, the gold does not: exist-91; exist-91 :ARG1 本季; exist-91 :ARG2 设计师; 争取-01 :ARG1 头衔; 头衔 :possessor 冠军; 争取-01 :aspect activity; exist-91 :aspect state
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: and :op1 专访-01; 专访-01; 专访-01 :ARG0 magazine; 专访-01 :ARG1 设计师; 专访-01 :mod 内页; 内页 :part 杂志; 杂志; 专访-01 :mod 特别; 专访-01 :aspect performance; and :op2 vehicle; vehicle; vehicle :name name; name :op3 "汽车"; vehicle :mod 型 ... (15 more)
  you have, the gold does not: and :op1 专访; 专访; 专访 :mod 特别; 专访 :place 内页; magazine :part 内页; and :op2 汽车; 汽车; 汽车 :quant 1; 汽车 :unit 辆; 汽车 :mod date-entity; 汽车 :mod product; product; product :name name; and :quant monetary-quantity ... (5 more)
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: 刊登-01 :ARG0 magazine; 25000
  you have, the gold does not: 刊登-01 :ARG1 magazine; identity-91 :aspect state; 得到-01 :mod 并; 并
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: and; and :op1 来到-01; and :op2 告知-01; 告知-01 :ARG1 设计师; 告知-01 :ARG2 identity-91; 赛季 :manner 团体; and :op3 分-01; 分-01; 分-01 :ARG0 节目组; 分-01 :ARG1 设计师; 分-01 :ARG2 队; 分-01 :temporal 事先; 分-01 :mod 并; 分-01 :aspect performance
  you have, the gold does not: consecutive; consecutive :op1 来到-01; consecutive :op2 告知-01; 告知-01 :ARG2 设计师; 告知-01 :ARG1 identity-91; 赛季 :mod 团体; identity-91 :aspect state; consecutive :op3 分为-01; 分为-01; 分为-01 :ARG0 节目组; 分为-01 :ARG1 设计师; 分为-01 :ARG2 队; 分为-01 :temporal 事先; 分为-01 :mod 并 ... (1 more)
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 为-02; 设计-01 :manner 风格; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :aspect performance; 须-01 :aspect state
  you have, the gold does not: 风格 :mod 设计; 设计; 风格 :possessor 设计师; 设计-01 :temporal 挑战; 挑战; 挑战 :mod 本次; 本次
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; 每队 :part 设计师; have-91 :ARG1 and; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天 ... (16 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 设计师; 设计师 :mod 每队; exist-91 :ARG2 and; 预算 :quant monetary-quantity; 时间 :quant 1; 时间 :unit 天; 时间 :purpose 完成-01; exist-91 :aspect state; 获得-01 :ARG0 者; 者; 优胜-01 :ARG0 者; 优胜-01 ... (6 more)
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师 :part 队; 队; 队 :mod 每; 每; 须-01 :ARG1 设计-01; and :op1 侍应服; 侍应服; 侍应服 :mod 男; and :op2 侍应服; 侍应服; 侍应服 :mod 女 ... (18 more)
  you have, the gold does not: and :op1 设计-01; 设计师 :mod 每队; 每队; 俱乐部 :mod 乒乓; 俱乐部 :mod 社交; and :op2 包含-01; and :op1 服; 服; 服 :mod 侍应; 侍应; 服 :mod and; and :op1 男; and :op2 女; and :op3 服 ... (13 more)
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; 设计师 :part 每队; have-91 :ARG1 and; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天 ... (26 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 设计师; 设计师 :mod 每队; exist-91 :ARG2 and; 预算 :quant monetary-quantity; 时间 :quant 1; 时间 :unit 天; 时间 :purpose 完成-01; exist-91 :aspect state; 获得-01 :ARG0 者; 者; 优胜-01 :ARG0 者; 优胜-01 ... (20 more)
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师 :part 队; 队 :quant 2; 须-01 :ARG1 设计-01; 用作-01 :ARG1 礼服; 用作-01; 用作-01 :ARG2 宣传-01; 宣传-01 :ARG1 company; company; company :name name; name :op1 "Surprise"; identity-91 :ARG1 company ... (30 more)
  you have, the gold does not: and :op1 设计-01; 设计师 :quant 2; 设计师 :unit 队; 礼服 :purpose 宣传-01; 宣传-01 :ARG1 品牌; 品牌 :mod 香水; name :op2 "·"; name :op3 "克隆"; identity-91 :ARG1 品牌; identity-91 :ARG2 product; product; product :name name; name :op1 "「"; name :op2 "Surprise" ... (12 more)
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; 设计师 :part 每队; have-91 :ARG1 and; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天 ... (37 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 设计师; 设计师 :mod 每队; exist-91 :ARG2 and; 预算 :quant monetary-quantity; 时间 :quant 1; 时间 :unit 天; 时间 :purpose 完成-01; exist-91 :aspect state; 获得-01 :ARG0 设计师; 设计师; 设计师 :quant 2; 设计师 :unit 位 ... (23 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师 :part 每队; 须-01 :ARG1 作为-01; 作为-01 :ARG1 and; and :op2 素材; 素材 :material 五金; 材料 :place 挑战; 作为-01 :purpose 设计-01; 作为-01 :aspect state
  you have, the gold does not: 设计师 :mod 每队; 设计-01 :manner 作为-01; 作为-01 :ARG1 素材; 素材 :mod and; and :op2 五金; 材料 :possessor 挑战; 作为-01 :aspect performance
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; 设计师 :part 每队; have-91 :ARG1 and; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天 ... (16 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 设计师; 设计师 :mod 每队; exist-91 :ARG2 and; 预算 :quant monetary-quantity; 时间 :quant 2; 时间 :unit 天; 时间 :purpose 完成-01; exist-91 :aspect state; 获得-01 :ARG0 者; 者; 优胜-01 :ARG0 者; 优胜-01 ... (6 more)
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: 设计师 :part organization; organization; organization :name name; organization :part 队员; organization; organization :name name; 加入-01 :ARG1 organization; 选择-01 :place 挑战; 挑战; 挑战 :mod 本次; 本次; 选择-01 :reason have-mod-91; have-mod-91; have-mod-91 :ARG0 人数 ... (6 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 consecutive; 设计师 :possessor social-group; social-group; social-group :name name; social-group :part 队员; social-group; social-group :name name; 加入-01 :ARG1 social-group; 选择-01 :mod 可; 可; 选择-01 :ARG0 social-group; have-reason-91 :ARG2 不均-01; 不均-01 ... (4 more)
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: 选择-01 :ARG0 organization; organization; organization :name name; 队员 :part organization; organization; organization :name name; 加入-01 :ARG1 organization; 选择-01 :mod 同样; consecutive :ARG2 选择-01; 选择-01 :ARG0 organization; 选择-01 :ARG1 individaul-person; individaul-person; individaul-person :name name; 选择-01 :mod 结果 ... (1 more)
  you have, the gold does not: 选择-01 :ARG0 队; 队; 队 :mod 同样; 队 :name name; social-group :part 队员; social-group; social-group :name name; 加入-01 :ARG1 队; 加入-01 :aspect performance; 选择-01 :mod 并; 并; 选择-01 :mod 可; 可; consecutive :op2 选择-01 ... (7 more)
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师 :part 每队; 须-01 :ARG1 作为-01; 材料 :place 挑战; 作为-01 :purpose 设计-01; 礼裙 :topic 晚会; 作为-01 :aspect state; 须-01 :temporal 后; 设计师 :mod 剩下; 剩下; 拍档 :mod 设计师
  you have, the gold does not: 设计师 :mod 每队; 礼裙 :mod 晚会; 设计-01 :manner 作为-01; 材料 :possessor 挑战; 作为-01 :aspect performance; 设计-01 :temporal 后; 剩下-01 :ARG1 设计师; 剩下-01; 剩下-01 :aspect state; 拍档 :possessor 设计师
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG2 时间; 不足-01 :ARG0 时间; 不足-01 :ARG2 temporal-quantity; have-91 :purpose 完成-01; have-91 :aspect state; have-91 :place 挑战; 晚会 :topic 毕业; 展示-01 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 展示-01 :ARG2 高中生 ... (12 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 设计师; 设计师 :temporal 挑战; exist-91 :ARG2 时间; 时间 :quant 不足-01; 不足-01 :ARG1 temporal-quantity; 时间 :purpose 完成-01; 完成-01 :ARG0 设计师; exist-91 :aspect state; 晚会 :mod 毕业; 前往-01 :temporal 晚上; 晚上; 前往-01 :mod 更 ... (24 more)
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 获得-01 :ARG0 优胜者; 优胜者; 优胜者 :place 挑战; 获得-01 :ARG1 权; 权; 权 :mod 豁免-01; 豁免-01; 豁免-01 :ARG1 淘汰-01; 淘汰-01; 淘汰-01 :aspect process; 豁免-01 :ARG2 挑战; 挑战 :ord ordinal-entity ... (8 more)
  you have, the gold does not: 获得-01 :ARG0 者; 者; 优胜-01 :ARG0 者; 优胜-01; 优胜-01 :aspect performance; 者 :possessor 挑战; 获得-01 :ARG1 豁免权; 豁免权; 豁免权 :mod 淘汰; 淘汰; 豁免权 :possessor 挑战; 挑战 :quant 1; 挑战 :unit 个; 挑战 :mod 最后 ... (2 more)
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 人; implicit-predicate :ARG2 队; implicit-predicate :aspect state; 须-01 :aspect state; and :op2 须-01; 须-01; 须-01 :ARG1 and; and; and :op1 为-01 ... (27 more)
  you have, the gold does not: consecutive; consecutive :op1 设计-01; 设计师 :mod 每队; 每队; 设计师 :part 队; 队 :part 人; 设计-01 :instrument 软件; 软件 :mod 设计; 设计; 设计 :ARG1 布料; 设计-01 :manner 为-02; 为-02; 为-02 :ARG0 building; building ... (8 more)
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; 设计师 :part 每队; have-91 :ARG2 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; have-91 :aspect state; have-91 :purpose 购买-01; 购买-01 :ARG0 设计师; and :op2 have-91; have-91 ... (11 more)
  you have, the gold does not: exist-91; exist-91 :ARG1 设计师; 设计师 :mod 每队; exist-91 :ARG2 and; and :op1 预算; 预算 :quant monetary-quantity; 预算 :purpose 购买-01; and :op2 时间; 时间 :quant 2; 时间 :unit 天; 时间 :purpose 完成-01; exist-91 :mod 并; 并; exist-91 :aspect state
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: 获得-01 :ARG0 优胜者; 优胜者; monetary-quantity :value 10000
  you have, the gold does not: 获得-01 :ARG0 者; 者; 优胜-01 :ARG0 者; 优胜-01; 优胜-01 :aspect performance; monetary-quantity :quant 10000
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01 :ARG1 and; and :op1 进行-04; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; have-manner-91 :polarity -; have-manner-91 :aspect state; 进行-04 :range 起; 进行-04 :aspect performance; and :op2 协助-02; 助手 :topic 缝纫; 协助-02 :place 挑战; have-reason-91 :ARG1 协助-02; 赛季 :manner 团体 ... (4 more)
  you have, the gold does not: but-91; but-91 :ARG1 告知-01; 剩下-01 :ARG1 设计师; 告知-01 :ARG1 进行-04; 进行-04 :manner 形式; 形式; 形式 :mod 队制; 进行-04 :temporal 起; 进行-04 :polarity -; 进行-04 :aspect state; but-91 :ARG2 have-reason-91; have-reason-91 :ARG1 and; and :op1 exist-91; exist-91 ... (11 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: 封面 :part 杂志; 设计-01 :affectee publication; publication; publication :name name; 设计-01 :place 挑战; and :op2 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG2 and; 预算 :mod monetary-quantity; 时间 :mod temporal-quantity; temporal-quantity; temporal-quantity :unit 天; temporal-quantity :quant 1 ... (2 more)
  you have, the gold does not: 设计师 :temporal 挑战; 封面 :mod 杂志; 设计-01 :affectee magazine; magazine; magazine :name name; and :op2 exist-91; exist-91; exist-91 :ARG1 设计师; exist-91 :ARG2 and; 预算 :quant monetary-quantity; 时间 :quant 1; 时间 :unit 天; 时间 :purpose 完成-01; exist-91 :aspect state
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: 封面 :part magazine; name :op2 "美国版"; magazine :time date-entity; 刊载-01 :ARG1 穿-01
  you have, the gold does not: 版 :part 封面; 版; 版 :mod 美国; 美国; magazine :part 版; 版 :temporal date-entity; 刊载-01 :ARG1 设计
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 前往-01; 时尚之都 :place continent; include-91 :ARG1 时尚之都; include-91; include-91 :ARG2 and; 助手 :topic 缝纫; implicit-predicate :ARG1 助手; implicit-predicate; implicit-predicate :ARG0 设计师; 时装 :manner 定制; 时装 :mod 高级
  you have, the gold does not: 助手 :mod 缝纫; 助手 :possessor 设计师; continent :part 时尚之都; identity-91 :ARG1 时尚之都; identity-91; identity-91 :ARG2 and; identity-91 :aspect state; 前往-01 :mod 分别; 分别; 时装 :mod 定制; 定制 :mod 高级
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: identity-91; identity-91 :ARG1 挑战; identity-91 :ARG2 生死战; identity-91 :ARG1 生死战; identity-91; identity-91 :ARG2 and; 运用-01 :ARG1 机会; ordinal-entity :unit 次; and :op2 须-01; 须-01; 须-01 :ARG0 individual-person; 须-01 :ARG1 留-01; 留-01; 留-01 :ARG0 individual-person ... (8 more)
  you have, the gold does not: 淘汰-01 :temporal 挑战; 挑战 :mod 上场; 上场; 运用-01 :ARG1 生死战; 给予-01 :ARG1 生死战; 机会 :unit 次; 给予-01 :aspect performance; 运用-01 :temporal 挑战; 挑战; 挑战 :mod 同样; and :op2 留在-01; 留在-01; 留在-01 :ARG1 individual-person; 留在-01 :ARG2 city ... (4 more)
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91; have-91 :ARG0 设计师; have-91 :ARG1 and; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 2; temporal-quantity :unit 天; identity-91 :aspect state ... (2 more)
  you have, the gold does not: exist-91; exist-91 :ARG1 设计师; exist-91 :ARG2 and; 预算 :quant monetary-quantity; 时间 :quant 2; 时间 :unit 天; 时间 :purpose 完成-01; exist-91 :aspect state
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :range 本季; ordinal-entity :value 1; ordinal-entity :mod 最后; ordinal-entity :unit 场; 设计师 :ARG1 晋身-00; 选出-01 :place 挑战; 挑战; 挑战 :mod 本次; 本次
  you have, the gold does not: 挑战 :quant 1; 挑战 :unit 场; 挑战 :mod 最后; 本季 :part 挑战; 晋身-00 :ARG0 设计师; 选出-01 :topic 挑战; 选出-01 :mod 并; 并
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 剩下-01 :ARG0 设计师; 须-01 :ARG1 运用-01; 运用-01; 运用-01 :ARG0 设计师; 运用-01 :ARG1 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; 运用-01 :purpose 设计-01; 系列 :topic 秋装 ... (16 more)
  you have, the gold does not: and :op1 设计-01; 剩下-01 :ARG1 设计师; 系列 :mod 秋装; 设计-01 :instrument 预算; 预算 :quant monetary-quantity; 设计-01 :temporal 内; 内 :op1 月; 月 :quant 4; 月 :unit 个; 个; and :op2 and; and; and :op1 拜访-01; and :op2 指导-01 ... (11 more)
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3; 设计-01 :unit 款; include-91 :ARG1 设计-01; include-91; include-91 :ARG2 系列 ... (10 more)
  you have, the gold does not: but-91; but-91 :ARG1 have-reason-91; have-reason-91 :ARG1 and; and :op1 展示-01; 展示-01; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计; 设计 :quant 3; 设计 :unit 款; 系列 :part 设计; 展示-01 :recipient 评审; 展示-01 :temporal 后; 展示-01 :aspect performance ... (4 more)
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 and; and :op1 运用-01; 运用-01; 运用-01 :ARG0 设计师; 运用-01 :ARG1 时间; 时间 :mod 剩下; 剩下; 运用-01 :purpose 完成-01; include-91 :ARG1 工作; include-91; include-91 :ARG2 and; and ... (27 more)
  you have, the gold does not: consecutive; consecutive :op1 继续-01; 继续-01; 继续-01 :ARG0 设计师; 继续-01 :ARG1 完成-01; 工作 :mod 准备; 准备; 工作 :mod 系列; 系列 :mod 时装周; 系列 :mod 最后; 完成-01 :instrument 时间; 剩下-01 :ARG1 时间; 剩下-01; 剩下-01 :aspect state ... (14 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 点出-01 :purpose 选出-01; 点出-01 :ARG1 and; and :op1 优点; 优点; and :op2 缺点; 缺点; and :part 系列; 系列 :mod 其; 其; 选出-01 :temporal 最后
  you have, the gold does not: and :op1 点出-01; 点出-01 :ARG1 优缺点; 优缺点; 优缺点 :possessor 系列; 系列 :possessor 评审; and :op2 选出-01; 选出-01 :medium 点出-01; 选出-01 :mod 并; 并; and :temporal 最后
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: 回顾-01 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 季; 设计师 :part implicit-argument; 编辑 :topic 时尚
  you have, the gold does not: 回顾-01 :ARG1 show; show; show :name name; name :op1 "第十一季"; 设计师 :mod show; show; show :name name; name; name :op1 "第十一季"; 编辑 :mod 时尚; name
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 首播-01(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 竞赛-01(s1)); (author :full-affirmative 设计-01(s1)); (author :full-affirmative 有关-01(s1)); (document-creation-time :before 有别-01(s2)); (有别-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 进行-04(s2)); (author :full-affirmative 有别-01(s2)); (show(s1) :same-entity 本季(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 担任-01(s3)); (担任-01(s3) :overlap 取代-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (author :full-affirmative 指导-02(s3)); (author :full-affirmative identity-91(s3)); (本季(s2) :same-entity 本季(s3)); (document-creation-time :before 争取-01(s4)); (本季(s3) :same-entity 本季(s4)); (document-creation-time :before 得到-01(s5)); (得到-01(s5) :overlap 专访-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 价值-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 获得-01(s5)); (获得-01(s5) :overlap 销售-01(s5)); (销售-01(s5) :before 设计-01(s5)); (author :full-affirmative 专访-01(s5)) ... (358 more)
  you have, the gold does not: (document-creation-time :before 首播-01(s1)); (document-creation-time :overlap and(s2)); (author :full-affirmative 有别于-00(s2)); (author :full-affirmative identity-91(s2)); (本季(s2) :same-entity 主持人(s3)); (document-creation-time :overlap exist-91(s4)); (author :full-affirmative exist-91(s4)); (主持人(s3) :same-entity 本季(s4)); (document-creation-time :overlap and(s5)); (author :full-affirmative 获得-01(s5)); (document-creation-time :overlap 得到-01(s6)); (document-creation-time :before consecutive(s7)); (author :full-affirmative 分为-01(s7)); (consecutive(s7) :after 为-02(s8)); (为-02(s8) :unspecified 设计-01(s8)); (为-02(s8) :after and(s9)); (author :full-affirmative exist-91(s9)); (author :full-affirmative 获得-01(s9)); (设计师(s8) :same-entity 设计师(s9)); (and(s9) :after and(s10)); (and(s10) :after and(s11)); (author :full-affirmative exist-91(s11)); (author :full-affirmative 获得-01(s11)); (author :full-affirmative 作为-01(s11)); (设计师(s10) :same-entity 设计师(s11)); (and(s11) :after and(s12)); (author :full-affirmative 设计-01(s12)); (author :full-affirmative 设计-01(s12)) ... (57 more)

### Differences between run 2 and the gold

Sentence 1 (天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播)
  the gold has, you do not: 首播-01 :ARG0 show; 首播-01 :place country; show :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; ordinal-entity :unit 季; 季; 节目 :mod 竞赛-01; 竞赛-01; 竞赛-01 :aspect performance; 有关-01 :ARG0 节目; 有关-01; 有关-01 :ARG2 设计-01; 设计-01 :aspect performance ... (1 more)
  you have, the gold does not: and; and :op1 identity-91; name :op3 "第十一季"; 节目 :mod 竞赛; 竞赛; 节目 :topic 设计-01; 设计-01 :aspect state; and :op2 首播-01; 首播-01 :ARG0 country; 首播-01 :ARG1 show
Sentence 2 (本季 有别于 以往 各季 ， 本季 为 团体 赛季 ， 所有 挑战赛 都 会 以 队制 形式 进行)
  the gold has, you do not: and :op1 有别-01; 有别-01; 有别-01 :ARG0 本季; 有别-01 :ARG1 各季; 各季; 各季 :temporal 以往; 有别-01 :aspect state; 进行-04 :aspect performance
  you have, the gold does not: and :op1 有别于-00; 有别于-00; 有别于-00 :ARG0 本季; 有别于-00 :ARG1 季; 季; 季 :mod 以往; 季 :quant 各; 各; 有别于-00 :aspect state; identity-91 :aspect state; 进行-04 :aspect process
Sentence 3 (本季 的 主持人 同样 为 超级 名模 海蒂·克隆 ， 她 会 联同 美丽 佳人 杂志 时尚 专栏 总监 担任 常座 评审 ， 而 由 本季 起 设计师 会 取)
  the gold has, you do not: 主持人 :mod 本季; 担任-01 :ARG0 individual-person; 担任-01 :aspect performance; 取代-01 :ARG1 person; person :name name; 取代-01 :ARG2 位置; identity-91 :ARG1 位置; identity-91 :ARG2 评审; identity-91; 指导-02 :ARG0 顾问; 指导-02; 指导-02 :ARG1 设计师; 设计师; 指导-02 :aspect performance ... (1 more)
  you have, the gold does not: 主持人 :possessor 本季; 担任-01 :ARG0 person; person :refer-person 3rd; person :refer-number singular; 担任-01 :aspect state; 取代-01 :ARG1 individual-person; 取代-01 :place 位置; 位置 :part 评审; 取代-01 :temporal 起; 起; 起 :op1 本季; individual-person; individual-person :name name; 顾问 :mod 指导 ... (2 more)
Sentence 4 (本季 有 16 位 设计师 争取 冠军 的 头衔)
  the gold has, you do not: 争取-01 :ARG2 头衔; 头衔 :mod 冠军; 争取-01 :aspect performance; 争取-01 :temporal 本季
  you have, the gold does not: exist-91; exist-91 :ARG1 本季; exist-91 :ARG2 设计师; 争取-01 :ARG1 头衔; 头衔 :possessor 冠军; 争取-01 :aspect process; exist-91 :aspect state
Sentence 5 (而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 )
  the gold has, you do not: and :op1 专访-01; 专访-01; 专访-01 :ARG0 magazine; 专访-01 :ARG1 设计师; 专访-01 :mod 内页; 内页 :part 杂志; 杂志; 专访-01 :mod 特别; 专访-01 :aspect performance; and :op2 vehicle; vehicle; vehicle :name name; name :op3 "汽车"; vehicle :mod 型 ... (21 more)
  you have, the gold does not: and :op1 专访; 专访; 专访 :mod 特别; 专访 :place 内页; magazine :part 内页; and :op2 汽车; 汽车; 汽车 :quant 1; 汽车 :unit 辆; 汽车 :mod car-make; car-make; car-make :name name; 汽车 :mod 型; 型 :mod date-entity ... (5 more)
Sentence 6 (而 联同 冠军 设计师 胜出 的 模特儿 并会 得到 刊登 美丽佳人 的 机会 ， 以及 由 欧莱雅 提供 的 二万五千美元)
  the gold has, you do not: 胜出-01 :aspect performance; 刊登-01 :ARG0 magazine; 刊登-01 :aspect performance; 25000; 提供-01 :aspect performance; 得到-01 :aspect performance
  you have, the gold does not: 刊登-01 :ARG1 magazine; 得到-01 :mod 并; 并; 得到-01 :aspect state
Sentence 7 (16位 设计师 来到 纽约 ， 并 被 告知 本季 为 团体 赛季 ， 而 节目组 并 事先 为 设计师 分为 两队)
  the gold has, you do not: and; and :op1 来到-01; and :op2 告知-01; 告知-01 :ARG1 设计师; 告知-01 :ARG2 identity-91; 赛季 :manner 团体; and :op3 分-01; 分-01; 分-01 :ARG0 节目组; 分-01 :ARG1 设计师; 分-01 :ARG2 队; 分-01 :temporal 事先; 分-01 :mod 并; 分-01 :aspect performance
  you have, the gold does not: consecutive; consecutive :op1 来到-01; consecutive :op2 告知-01; 告知-01 :ARG1 identity-91; 赛季 :mod 团体; identity-91 :quote 告知-01; identity-91 :aspect state; 告知-01 :ARG2 设计师; 告知-01 :mod 并; consecutive :op3 分为-01; 分为-01; 分为-01 :ARG0 节目组; 分为-01 :ARG1 设计师; 分为-01 :ARG2 队 ... (4 more)
Sentence 8 (本次 挑战 每位 设计师 须 以 纽约 为 灵感 ， 设计 一款 能够 代表 自己 设计 风格 的 时装)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 为-02; 为-02 :ARG0 city; 设计-01 :manner 风格; 设计-01; 设计-01 :ARG0 设计师; 代表-01 :aspect state; 设计-01 :aspect performance; 须-01 :aspect state
  you have, the gold does not: 为-02 :ARG0 设计师; 为-02 :ARG2 city; 为-02 :temporal 挑战; 挑战; 挑战 :mod 本次; 本次; 风格 :mod 设计; 设计; 风格 :possessor 设计师
Sentence 9 (每队 设计师 会 有 1000 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; 每队 :part 设计师; have-91 :ARG1 and; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天 ... (16 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 设计师; 设计师 :mod 每队; exist-91 :ARG2 and; 预算 :quant monetary-quantity; 时间 :quant 1; 时间 :unit 天; 时间 :purpose 完成-01; exist-91 :aspect state; 获得-01 :ARG0 者; 者; 胜-01 :ARG0 者; 胜-01 ... (5 more)
Sentence 10 (每队 设计师 须 为 由 知名 演员 苏珊·莎朗顿 创办 的 乒乓 社交 俱乐部 设计 5款 工作 制服 ， 当中 包含 男 、 女 侍应 服 和 球童 服 ，)
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师 :part 队; 队; 队 :mod 每; 每; 须-01 :ARG1 设计-01; and :op1 侍应服; 侍应服; 侍应服 :mod 男; and :op2 侍应服; 侍应服; 侍应服 :mod 女 ... (7 more)
  you have, the gold does not: and :op1 设计-01; 设计师 :mod 每队; 每队; 俱乐部 :mod 乒乓; 俱乐部 :mod 社交; and :op2 包含-01; and :op1 服; 服; 服 :mod 侍应; 侍应; 服 :mod and; and :op1 男; and :op2 女; and :op2 服 ... (6 more)
Sentence 11 (每队 设计师 会 有 500 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜者 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 ， 其 优胜 设计)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; 设计师 :part 每队; have-91 :ARG1 and; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天 ... (26 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 设计师; 设计师 :mod 每队; exist-91 :ARG2 and; 预算 :quant monetary-quantity; 时间 :quant 1; 时间 :unit 天; 时间 :purpose 完成-01; exist-91 :aspect state; 获得-01 :ARG0 者; 者; 胜-01 :ARG0 者; 胜-01 ... (16 more)
Sentence 12 (两队 设计师 须 为 海蒂 · 克隆 设计 两款 用作 宣传 其 香水品牌 「 Surprise 」 的 礼服 ， 而 每队 设计师 须 设计 4 款 用作 拍)
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 设计师 :part 队; 队; 队 :quant 2; 须-01 :ARG1 设计-01; 用作-01 :ARG1 礼服; 用作-01; 用作-01 :ARG2 宣传-01; 宣传-01 :ARG1 company; company; company :name name; identity-91 :ARG1 company ... (29 more)
  you have, the gold does not: and :op1 设计-01; 设计师 :mod 两队; 两队; 礼服 :purpose 宣传-01; 宣传-01 :ARG1 品牌; 品牌 :mod 香水; name :op2 "·"; name :op3 "克隆"; identity-91 :ARG1 品牌; identity-91 :ARG2 product; product; product :name name; and :op2 设计-01; 礼服 :purpose 拍摄-01 ... (7 more)
Sentence 13 (每队 设计师 会 有 1200 美元 的 预算 和 一天 的 时间 完成 作品 ， 而 优胜 的 两位 设计师 不仅 会 获得 下一场 挑战 的 淘汰 豁免权 )
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; 设计师 :part 每队; have-91 :ARG1 and; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天 ... (37 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 设计师; 设计师 :mod 每队; exist-91 :ARG2 and; 预算 :quant monetary-quantity; 时间 :quant 1; 时间 :unit 天; 时间 :purpose 完成-01; exist-91 :aspect state; 获得-01 :ARG0 设计师; 设计师; 设计师 :quant 2; 设计师 :unit 位 ... (23 more)
Sentence 14 (每队 设计师 须 以 花 和 五金 素材 作为 本次 挑战 的 材料 ， 设计 一个 包含 6 款 设计 的 系列)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师 :part 每队; 须-01 :ARG1 作为-01; 作为-01 :ARG1 and; and :op2 素材; 素材 :material 五金; 材料 :place 挑战
  you have, the gold does not: 作为-01 :ARG0 设计师; 设计师 :mod 每队; 作为-01 :ARG1 素材; 素材 :mod and; and :op2 五金; 挑战 :part 材料
Sentence 15 (每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; 设计师 :part 每队; have-91 :ARG1 and; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天 ... (16 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 设计师; 设计师 :mod 每队; exist-91 :ARG2 and; 预算 :quant monetary-quantity; 时间 :quant 2; 时间 :unit 天; 时间 :purpose 完成-01; exist-91 :aspect state; 获得-01 :ARG0 者; 者; 胜-01 :ARG0 者; 胜-01 ... (5 more)
Sentence 16 (鉴于 两队 人数 不均 的 关系 ， 本次 挑战 梦之队 的 设计师 可 选择 保持真我队 的 两名 队员 加入 梦之队 ， 结果 梦之队 选择 了 Layan)
  the gold has, you do not: 设计师 :part organization; organization; organization :name name; 选择-01 :ARG1 队员; organization :part 队员; organization; organization :name name; 加入-01 :ARG1 organization; 选择-01 :place 挑战; 选择-01 :reason have-mod-91; have-mod-91; have-mod-91 :ARG0 人数; 人数 :part 队; have-mod-91 :ARG2 不均 ... (4 more)
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 consecutive; social-group :part 设计师; social-group; social-group :name name; 设计师 :temporal 挑战; 选择-01 :ARG1 加入-01; social-group :part 队员; social-group; social-group :name name; 加入-01 :ARG1 social-group; 选择-01 :ARG0 social-group; have-reason-91 :ARG2 均-01; 均-01 ... (4 more)
Sentence 17 (而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle)
  the gold has, you do not: 选择-01 :ARG0 organization; organization; organization :name name; 选择-01 :ARG1 队员; 队员 :part organization; organization; organization :name name; 加入-01 :ARG1 organization; consecutive :ARG2 选择-01; 选择-01 :ARG0 organization; 选择-01 :ARG1 individaul-person; individaul-person; individaul-person :name name; 选择-01 :mod 结果 ... (1 more)
  you have, the gold does not: 选择-01 :ARG0 social-group; social-group; social-group :name name; 选择-01 :ARG1 加入-01; social-group :part 队员; social-group; social-group :name name; 加入-01 :ARG1 social-group; 加入-01 :aspect performance; consecutive :op2 选择-01; 选择-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural ... (3 more)
Sentence 18 (剩下 的 十强 设计师 在 重新 选择 其 拍档 后 ， 每队 设计师 须 以 胶带 作为 本次 挑战 的 材料 设计 一款 毕业 晚会 礼裙)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 设计师 :part 每队; 须-01 :ARG1 作为-01; 材料 :place 挑战; 礼裙 :topic 晚会; 须-01 :temporal 后; 设计师 :mod 剩下; 剩下; 拍档 :mod 设计师
  you have, the gold does not: 作为-01 :ARG0 设计师; 设计师 :mod 每队; 挑战 :part 材料; 作为-01 :temporal 后; 剩下-01 :ARG1 设计师; 剩下-01; 拍档 :possessor 设计师; 礼裙 :mod 晚会
Sentence 19 (本次 挑战 设计师 会 有 不足 一天 的 时间 完成 作品 ， 而 晚上 更 会 前往 某学校 的 毕业 晚会 向 高中生 展示 其 设计 ， 而 高中生 并)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG2 时间; 不足-01 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :unit 天; temporal-quantity :quant 1; have-91 :purpose 完成-01; have-91 :aspect state; have-91 :place 挑战; 晚会 :topic 毕业; 晚会 :place 学校; 展示-01 :ARG1 设计-01 ... (11 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 设计师; 设计师 :temporal 挑战; exist-91 :ARG2 时间; 不足-01 :ARG1 天; 天 :quant 1; 时间 :purpose 完成-01; 完成-01 :ARG0 设计师; exist-91 :aspect state; 晚会 :mod 毕业; 晚会 :possessor 学校; 前往-01 :temporal 晚上; 晚上 ... (19 more)
Sentence 20 (而 本次 挑战 的 优胜者 会 获得 本季 最后 一个 下一场 挑战 的 淘汰 豁免权)
  the gold has, you do not: and; and :op1 获得-01; 获得-01 :ARG0 优胜者; 优胜者; 优胜者 :place 挑战; 获得-01 :ARG1 权; 权; 权 :mod 豁免-01; 豁免-01; 豁免-01 :ARG1 淘汰-01; 淘汰-01 :aspect process; 豁免-01 :ARG2 挑战; 挑战 :ord ordinal-entity; ordinal-entity ... (7 more)
  you have, the gold does not: 获得-01 :ARG0 者; 者; 胜-01 :ARG0 者; 胜-01; 胜-01 :place 挑战; 获得-01 :ARG1 豁免权; 豁免权; 豁免权 :topic 淘汰-01; 挑战 :part 豁免权; 挑战 :quant 1; 挑战 :unit 个; have-degree-91 :ARG1 挑战; have-degree-91; have-degree-91 :ARG2 后 ... (4 more)
Sentence 21 (设计师 须 以 两人 一队 ， 每队 设计师 须 以 所罗门·R·古根汉美术馆 为 灵感 ， 运用 惠普公司 提供 的 布料 设计 软件 设计 花纹 布料 ， )
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 implicit-predicate; implicit-predicate; implicit-predicate :ARG0 人; implicit-predicate :ARG2 队; implicit-predicate :aspect state; 须-01 :aspect state; and :op2 须-01; 须-01; 须-01 :ARG1 and; and :op1 为-01; 为-01 ... (12 more)
  you have, the gold does not: and :op1 identity-91; identity-91; identity-91 :ARG1 设计师; identity-91 :ARG2 队; 队 :part 人; identity-91 :aspect state; and :op2 为-02; 为-02; 为-02 :ARG0 设计师; 设计师; 设计师 :mod 每队; 每队; 为-02 :ARG1 灵感; 为-02 :ARG2 museum ... (8 more)
Sentence 22 (每队 设计师 并会 有 200 美元 的 预算 购买 其他 布料 和 两天 的 时间 完成 作品)
  the gold has, you do not: and :op1 have-91; have-91; have-91 :ARG1 设计师; 设计师 :part 每队; have-91 :ARG2 预算; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; have-91 :aspect state; have-91 :purpose 购买-01; and :op2 have-91; have-91; have-91 :ARG1 设计师 ... (10 more)
  you have, the gold does not: exist-91; exist-91 :ARG1 设计师; 设计师 :mod 每队; exist-91 :ARG2 and; and :op1 预算; 预算 :quant monetary-quantity; 预算 :purpose 购买-01; and :op2 时间; 时间 :quant 2; 时间 :unit 天; 时间 :purpose 完成-01; exist-91 :mod 并; 并; exist-91 :aspect state
Sentence 23 (而 优胜者 会 获得 一部 笔记本 计算机 以及 由 惠普公司 提供 的 一 万美元)
  the gold has, you do not: 获得-01 :ARG0 优胜者; 优胜者; monetary-quantity :value 10000; 提供-01 :aspect performance; 获得-01 :aspect performance
  you have, the gold does not: 获得-01 :ARG0 者; 者; 胜-01 :ARG0 者; 胜-01; monetary-quantity :quant 10000; 获得-01 :aspect state
Sentence 24 (剩下 的 五强 设计师 被 告知 由 本次 挑战 起 所有 挑战 不会 以 队制 形式 进行 ， 但 鉴于 本季 为 团体 赛季 ， 设计师 在 其后 的 挑战)
  the gold has, you do not: 告知-01 :ARG1 and; and :op1 进行-04; have-manner-91 :ARG1 进行-04; have-manner-91; have-manner-91 :ARG2 队制; have-manner-91 :polarity -; have-manner-91 :aspect state; 进行-04 :range 起; 进行-04 :aspect performance; and :op2 协助-02; 助手 :topic 缝纫; 协助-02 :place 挑战; have-reason-91 :ARG1 协助-02; 赛季 :manner 团体 ... (6 more)
  you have, the gold does not: and :op1 告知-01; 告知-01 :ARG1 but-91; but-91; but-91 :ARG1 进行-04; 进行-04 :polarity -; 进行-04 :manner 形式; 形式; 形式 :mod 队制; 进行-04 :temporal 起; 进行-04 :quote 告知-01; 进行-04 :aspect process; but-91 :ARG2 have-reason-91; have-reason-91 :ARG1 exist-91; exist-91 ... (14 more)
Sentence 25 (本次 挑战 设计师 要 为 美丽佳人 设计 一套 杂志 封面 时装 ， 而 每位 设计师 会 有 250 美元 的 预算 及 一天 的 时间 完成 作品)
  the gold has, you do not: 时装 :mod 封面; 封面 :part 杂志; 设计-01 :affectee publication; publication; publication :name name; 设计-01 :place 挑战; and :op2 have-91; have-91; have-91 :ARG1 设计师; have-91 :ARG2 and; 预算 :mod monetary-quantity; 时间 :mod temporal-quantity; temporal-quantity; temporal-quantity :unit 天 ... (3 more)
  you have, the gold does not: 设计师 :temporal 挑战; 时装 :topic 封面; 杂志 :part 封面; 设计-01 :affectee magazine; magazine; magazine :name name; and :op2 exist-91; exist-91; exist-91 :ARG1 设计师; exist-91 :ARG2 and; 预算 :quant monetary-quantity; 时间 :quant 1; 时间 :unit 天; 时间 :purpose 完成-01 ... (1 more)
Sentence 26 (而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上)
  the gold has, you do not: 封面 :part magazine; magazine :time date-entity; 刊载-01 :ARG1 穿-01
  you have, the gold does not: magazine :part 封面; magazine :mod 号; 号; date-entity :part 号; 刊载-01 :ARG1 设计
Sentence 27 (设计师 须 分别 联同 其 缝纫 助手 前往 欧洲 的 时尚之都 ： 伦敦 、 巴黎 、 柏林 以及 巴塞罗那 汲取 灵感 设计 一款 高级 定制 时装)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 前往-01; 时尚之都 :place continent; include-91 :ARG1 时尚之都; include-91; include-91 :ARG2 and; 助手 :topic 缝纫; implicit-predicate :ARG1 助手; implicit-predicate; implicit-predicate :ARG0 设计师; 前往-01 :purpose and; and; and :op1 汲取-01 ... (3 more)
  you have, the gold does not: 助手 :mod 缝纫; 助手 :possessor 设计师; continent :part 时尚之都; identity-91 :ARG1 时尚之都; identity-91; identity-91 :ARG2 and; 前往-01 :mod 分别; 分别; 前往-01 :purpose 汲取-01; 汲取-01 :purpose 设计-01; 时装 :mod 定制; 定制 :mod 高级
Sentence 28 (而 本次 挑战 同样 是 在 上场 挑战中 险 被 淘汰 的 Michelle 运用 评审们 给予 其 第 2 次 机会 的 生死战 ， 而 她 却 须 留在 )
  the gold has, you do not: identity-91 :ARG1 挑战; identity-91 :ARG2 生死战; identity-91; identity-91 :ARG2 and; 运用-01 :ARG1 机会; ordinal-entity :unit 次; and :op2 须-01; 须-01; 须-01 :ARG0 individual-person; 须-01 :ARG1 留-01; 留-01; 留-01 :ARG0 individual-person; 留-01 :ARG1 city; 留-01 :mod 却 ... (5 more)
  you have, the gold does not: 淘汰-01 :place 挑战; 挑战 :mod 上场; 上场; 运用-01 :ARG1 生死战; identity-91 :ARG2 机会; 机会 :unit 次; 给予-01 :aspect performance; 运用-01 :temporal 挑战; 挑战; 运用-01 :mod 同样; and :op2 留在-01; 留在-01; 留在-01 :ARG1 individual-person; 留在-01 :ARG2 city ... (3 more)
Sentence 29 (而 每位 设计师 会 有 1000 美元 的 预算 及 两天 的 时间 完成 作品)
  the gold has, you do not: have-91; have-91 :ARG0 设计师; have-91 :ARG1 and; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; identity-91 :ARG1 时间; identity-91; identity-91 :ARG2 temporal-quantity; temporal-quantity; temporal-quantity :quant 2; temporal-quantity :unit 天; identity-91 :aspect state ... (2 more)
  you have, the gold does not: exist-91; exist-91 :ARG1 设计师; exist-91 :ARG2 and; 预算 :quant monetary-quantity; 时间 :quant 2; 时间 :unit 天; 时间 :purpose 完成-01; exist-91 :aspect state
Sentence 30 (本次 挑战 同样 是 本季 最后 一场 挑战 ， 评审们 并 会 在 本次 挑战 中 选出 能够 晋身 时装周 的 设计师)
  the gold has, you do not: 挑战 :ord ordinal-entity; ordinal-entity; ordinal-entity :range 本季; ordinal-entity :value 1; ordinal-entity :mod 最后; 最后; ordinal-entity :unit 场; 设计师 :ARG1 晋身-00; 晋身-00 :aspect performance; 选出-01 :place 挑战; 挑战; 挑战 :mod 本次; 本次
  you have, the gold does not: 挑战 :quant 1; 挑战 :unit 场; have-degree-91 :ARG1 挑战; have-degree-91; have-degree-91 :ARG2 后; 后; have-degree-91 :ARG3 最; 最; 本季 :part 挑战; 晋身-00 :ARG0 设计师; 晋身-00 :aspect state; 选出-01 :topic 挑战; 选出-01 :mod 并; 并
Sentence 31 (剩下 的 四强 设计师 须 在 四个月内 运用 一万美元 的 预算 设计 一个 包含 12 款 设计 的 秋装 系列 ， 而 工作 期间 提姆·冈恩 并 会 亲)
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 剩下-01 :ARG0 设计师; 剩下-01 :aspect state; 须-01 :ARG1 运用-01; identity-91 :ARG1 预算; identity-91; identity-91 :ARG2 monetary-quantity; identity-91 :aspect state; 系列 :topic 秋装; 设计-01 :range 内; temporal-quantity :unit 月; 月 ... (14 more)
  you have, the gold does not: and :op1 运用-01; 剩下-01 :ARG1 设计师; 预算 :quant monetary-quantity; 运用-01 :temporal 内; temporal-quantity :unit 个月; 个月; 系列 :mod 秋装; and :op2 and; and; and :op1 拜访-01; and :op2 指导-02; 指导-02; 指导-02 :ARG0 individual-person; 指导-02 :ARG1 设计师 ... (17 more)
Sentence 32 (但 鉴于 只有 3 人 晋身 时装周 关系 ， 四强 设计师 于 回到 纽约 后 须 向 评审们 展示 其 系列 当中 的 3 款 设计 ， 并 由 评审们 选)
  the gold has, you do not: and :op1 须-01; 须-01; 须-01 :ARG0 设计师; 须-01 :ARG2 展示-00; 展示-00; 展示-00 :ARG0 设计师; 展示-00 :ARG1 设计-01; 设计-01; 设计-01 :ARG0 设计师; 设计-01 :quant 3; 设计-01 :unit 款; include-91 :ARG1 设计-01; include-91; include-91 :ARG2 系列 ... (13 more)
  you have, the gold does not: but-91; but-91 :ARG1 have-reason-91; have-reason-91 :ARG1 and; and :op1 展示-01; 展示-01; 展示-01 :ARG0 设计师; 展示-01 :ARG1 设计; 设计; 设计 :quant 3; 设计 :unit 款; 系列 :part 设计; 展示-01 :recipient 评审; 展示-01 :temporal 后; 展示-01 :aspect performance ... (6 more)
Sentence 33 (三强 设计师 须 运用 剩下 的 时间 继续 完成 最后 时装周 系列 的 准备 工作 ， 为 模特儿 试衣 ， 与 造型师 讨论 发型 和 化妆 的 设计 ，)
  the gold has, you do not: 须-01; 须-01 :ARG0 设计师; 须-01 :ARG1 and; and :op1 运用-01; 时间 :mod 剩下; 剩下; 运用-01 :purpose 完成-01; include-91 :ARG1 工作; include-91; include-91 :ARG2 and; and; and :op1 试-01; 试-01; 试-01 :ARG0 模特儿 ... (23 more)
  you have, the gold does not: consecutive; consecutive :op1 继续-01; 继续-01; 继续-01 :ARG0 设计师; 继续-01 :ARG1 完成-01; 工作 :topic 准备-01; 系列 :mod 最后; 系列 :mod 时装周; 完成-01 :manner 运用-01; 剩下-01 :ARG1 时间; 剩下-01; 运用-01 :aspect process; 完成-01 :aspect process; 继续-01 :aspect process ... (13 more)
Sentence 34 (最后 ， 评审们 会 透过 点出 其 系列 的 优缺点 ， 并 选出 本季 的 冠军)
  the gold has, you do not: 冠军 :mod 本季; 点出-01 :purpose 选出-01; 点出-01; 点出-01 :ARG0 评审; 点出-01 :ARG1 and; and :part 系列; 系列 :mod 其; 其; 点出-01 :aspect performance
  you have, the gold does not: 本季 :part 冠军; 选出-01 :medium 点出-00; 点出-00; 点出-00 :ARG0 评审; 点出-00 :ARG1 and; 系列 :part and; 系列 :possessor 评审; 点出-00 :aspect performance; 选出-01 :mod 并; 并
Sentence 35 (本集 为 第十一季 回顾 ， 所有 第十一季 的 设计师 会 联同 美丽佳人 高级 时尚 编辑 一同 回顾 本季 往事)
  the gold has, you do not: 回顾-01 :ARG1 implicit-argument; implicit-argument; implicit-argument :ord ordinal-entity; ordinal-entity :unit 季; 设计师 :part implicit-argument; 往事 :mod 本季; 编辑 :topic 时尚; 回顾-01 :aspect performance
  you have, the gold does not: 回顾-01 :ARG1 季; 季 :ord ordinal-entity; 回顾-01 :aspect state; 季 :part 设计师; 季; 季 :ord ordinal-entity; ordinal-entity; ordinal-entity :value 11; 本季 :part 往事; 编辑 :mod 时尚
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (date-entity(s1) :overlap 首播-01(s1)); (document-creation-time :overlap identity-91(s1)); (author :full-affirmative 竞赛-01(s1)); (author :full-affirmative 设计-01(s1)); (author :full-affirmative 有关-01(s1)); (document-creation-time :before 有别-01(s2)); (有别-01(s2) :overlap identity-91(s2)); (identity-91(s2) :overlap 进行-04(s2)); (author :full-affirmative 有别-01(s2)); (show(s1) :same-entity 本季(s2)); (document-creation-time :before identity-91(s3)); (identity-91(s3) :overlap 担任-01(s3)); (担任-01(s3) :overlap 取代-01(s3)); (取代-01(s3) :overlap identity-91(s3)); (author :full-affirmative 指导-02(s3)); (author :full-affirmative identity-91(s3)); (document-creation-time :before 争取-01(s4)); (author :full-affirmative 争取-01(s4)); (document-creation-time :before 得到-01(s5)); (得到-01(s5) :overlap 专访-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 价值-01(s5)); (得到-01(s5) :overlap 提供-01(s5)); (得到-01(s5) :overlap 获得-01(s5)); (获得-01(s5) :overlap 销售-01(s5)); (销售-01(s5) :before 设计-01(s5)); (author :full-affirmative 专访-01(s5)); (author :full-affirmative 提供-01(s5)) ... (357 more)
  you have, the gold does not: (document-creation-time :before 首播-01(s1)); (document-creation-time :overlap 进行-04(s2)); (author :full-affirmative 有别于-00(s2)); (author :full-affirmative identity-91(s2)); (document-creation-time :overlap 担任-01(s3)); (同样(s3) :subset-of 本季(s3)); (document-creation-time :overlap exist-91(s4)); (author :full-affirmative exist-91(s4)); (document-creation-time :overlap 得到-01(s5)); (document-creation-time :overlap 得到-01(s6)); (来到-01(s7) :before document-creation-time); (来到-01(s7) :after 告知-01(s7)); (告知-01(s7) :after 分为-01(s7)); (告知-01(s7) :full-affirmative identity-91(s7)); (author :full-affirmative 分为-01(s7)); (分为-01(s7) :after 设计-01(s8)); (为-02(s8) :unspecified 设计-01(s8)); (设计-01(s8) :after 完成-01(s9)); (author :full-affirmative exist-91(s9)); (author :full-affirmative 获得-01(s9)); (完成-01(s9) :after 设计-01(s10)); (设计-01(s10) :after 完成-01(s11)); (author :full-affirmative exist-91(s11)); (author :full-affirmative 获得-01(s11)); (author :full-affirmative 作为-01(s11)); (完成-01(s11) :after 设计-01(s12)); (author :full-affirmative 设计-01(s12)); (author :full-affirmative 设计-01(s12)) ... (85 more)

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
