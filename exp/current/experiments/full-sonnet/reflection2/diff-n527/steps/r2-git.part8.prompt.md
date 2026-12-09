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
- **Complements of 决定, 协助, 需要, 让 and 须/必须, and purpose clauses (为了 X), take `:unspecified` from their governing event:** `(决定-01 :unspecified 协助-02)`, `(协助-02 :unspecified 寻找-01)`, `(来到-01 :unspecified 调查-01)`, `(让-02 :unspecified 移动-01)`. **须/必须/要 is always its own node `须-01` (ARG0 the person, ARG1 the action, aspect state)**; never drop it. 每位 设计师 须 设计 X → `(须-01 :ARG0 (设计师 …) :ARG1 (设计-01 :ARG0 设计师 …))`, with (author :full-affirmative 设计师), (设计师 :full-affirmative 须-01), (须-01 :unspecified 设计-01). Both runs dropped 须 in 12 sentences of doc 14.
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
- Exceptions to splitting 者: 优胜者 stays one node `(优胜者)` (gold doc 14, every sentence). 淘汰 豁免权 of 下一场 挑战 → `(权 :mod (豁免-01 :ARG1 (淘汰-01 :place (挑战 :mod (下一场)))))`.
- 告知-01: ARG1 the person told and ARG2 the content in the gold (被 告知 本季 为 团体 赛季 → `(告知-01 :ARG1 designers :ARG2 (identity-91 …))`). The content of 告知 takes no `:quote` and is `(author :full-affirmative …)`.
- 鉴于 X (的 关系) ，Y → the reason sits on the result event: `(Y … :ARG1-of (have-reason-91 :ARG2 X))` or `(Y … :reason X)`, never have-reason-91 or but-91 at the root. 但 鉴于 … was written without but-91 in the gold (doc 14 s24, s32). A trailing 结果 → `:mod (结果)` on the event.
- Senses from gold doc 14: 有关-01 (ARG0 the thing, ARG2 the topic: 有关 时装 设计 的 节目 → `(节目 :ARG0-of (有关-01 :ARG2 (设计-01 …)))`); 竞赛-01 (竞赛 节目 → `:mod (竞赛-01)`); 有别-01 (not 有别于-00); 用作-01 (礼服 用作 宣传 X → `(礼服 :ARG1-of (用作-01 :ARG2 (宣传-01 …)))`, not `:purpose`); 价值 N → `:ARG0-of (价值-01 :ARG1 (monetary-quantity …))`; 专访 → `(专访-01 :ARG0 magazine :ARG1 the person interviewed)`.
- A season number is not part of a show's name: 天桥 骄子 第十一季 → `(show :name (name "天桥" "骄子") :ord (ordinal-entity :value 11 :unit (季)))`. 本次 挑战 framing an event (本次 挑战 设计师 …, 在 本次 挑战 中 选出) → `:place (挑战 :mod (本次))` on the event, not `:temporal` or `:topic`.
- A car model with a generic head is a vehicle name: 2013年 型 Lexus GS 汽车 → `(vehicle :name (name "Lexus" "GS" "汽车") :mod (型 :temporal (date-entity :year 2013)))`. In plot and show summaries, dynamic events (获得, 得到, 进行, 担任, 争取), including ones the rules say will happen, are `performance`, not state, activity or process.

## Edits so far (most recent last)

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
- applied modify: Gold doc 14 wrote 须-01 nodes in s8, s10, s12, s14, s18, s21, s27, s28, s31-s33; both runs dropped them
- applied modify: Gold doc 14 s4, s9, s11, s13, s15, s22, s29 used have-91 or no 有 node; both runs wrote exist-91
- applied add: Both runs split 优胜者 and flattened 豁免权
- applied add: Gold doc 14 s7 and s24; the runs reversed the roles and run 2 added :quote
- applied modify: Gold doc 14 has no cross-sentence chain; both runs chained, and run 2 also inverted the DCT link
- applied add: Both runs built have-reason-91 or but-91 roots for 鉴于 and dropped 结果
- applied add: Both runs wrote :topic or :purpose and bare nouns, or guessed -00, for these words
- applied add: Both runs put 第十一季 in the name and used :temporal or :topic for 本次 挑战
- applied add: The runs wrote product or car-make for the car and state/process aspects; gold doc 14 has vehicle and performance

The practice material is given to you in 11 parts; this is part 8. The current notes already hold what you wrote from the earlier parts.

## Practice document 15 (zh-t0001)

The document, one sentence per line: the sentence number, a tab, its words.

1	《 世界 新闻 周报 》 是 一份 已经 停止 发行 的 美国 超市 小报 ， 以 报导 奇闻 轶事 、 都 会 传奇 、 恶搞 新闻 而 闻名 。
2	该 周报 综合 了 各式各样 奇怪 的 新闻 与 专栏 ， 其中 许多 内容 都 未经 一般 的 新闻 查证 程序 。
3	该 周报 也 曾经 短暂 的 拥有 过 一个 属 自己 的 电视 节目 。
4	目前 《 世界 新闻 周报 》 的 纸本 已经 停刊 ， 不过 仍 继续 发行 网络版 。
5	由于 其 荒诞不经 的 内容 ， 该 周报 被 称为 美国 历史 上 最富 创意 的 报纸 。
6	《 世界 新闻 周报 》 创刊 于 1979 年 。
7	创始人 格内洛索 · 波普 因为 旗下 的 八卦 小报 《 国家 询问 报 》 将 由 黑白 版面 改为 彩色 版面 ， 为 充分 运用 遗留 下来 的 黑白 印刷机 ， 于是 创立 了 黑白 版面 的 《 世界 新闻 周报 》 ， 容纳 那些 不 符合 《 国家 询问 报 》 标准 的 文章 。
8	黑白 印刷 也 成 了 该刊 的 特色 。
9	在 1980 年代 ， 《 世界 新闻 周报 》 发行量 达到 120 万 份 。
10	不过 至 2007 年 ， 该刊 发行量 已经 跌至 8 万 3 千份 。
11	2007 年 7 月 ， 母公司 美国 媒体 公司 停止 了 《 世界 新闻 周报 》 的 发行 ， 不过 周报 的 网络版 仍 继续 生存 。
12	虽然 《 世界 新闻 周报 》 宣称 他们 的 报导 都是 真实 的 （ 他们 的 标语 ： 「 只 报导 事实 ： 世界 新闻 周报 ！ 」 ） ， 不过 大部分 的 报导 都 以 博君一笑 为 目的 。
13	他们 经常 报导 的 题材 有 外星人 、 古代 航天员 、 时间 旅行 、 大脚 、 欧帕兹 等 ， 他们 甚至 创造 出 一些 在 他们 的 新闻 中 重复 出现 的 虚拟 人物 如 蝙蝠 男孩 、 外星人 P ' Lod 等 。
14	其中 最大宗 可 算是 外星人 地球 活动 。
15	美国 前 第一夫人 希拉里 · 克林顿 就 被 指 与 外星人 P ' Lod 有 暧昧 关系 ， 后来 还 领养 外星 宝宝 。
16	2000 年 总统大选 时 ， 该刊 报导 「 外星人 支持 布什 当 总统 」 ， 还 注销 了 双方 握手 的 合成 照片 ， 甚至 指 柯林顿 1992 年 也 靠 外星人 背书 当选 。
17	不过 周报 内容 虽然 荒唐 ， 但 其 编辑 也 有 能力 在 标题 点 出 真实 新闻 的 荒谬 与 可笑 。
18	如 全世界 在 争论 复制人 的 道德 问题 时 ， 它 在 显著 位置 刊登 一篇 「 苏联 复制 一万个 希特勒 」 。
19	为了 讽刺 美国 的 外交 政策 ， 他们 也 报导 了 一篇 「 美国 买通 外星人 去 追杀 宾拉登 」 。
20	该刊 的 一篇 新闻 「 12 位 美国 参议员 是 外星人 ！ 」 甚至 被 好事者 贴到 了 美国 参议院 记者团 的 墙上 。
21	某些 记者 开玩笑 的 批评 道 ， 该 新闻 至少 少算 了 三到 四个 在 参议院 中 的 外星人 。
22	在 其他 的 八卦 小报 纷纷 转向 报导 名人 隐私 与 八卦 的 同时 ， 只有 《 世界 新闻 周报 》 仍 坚持 报导 这些 为 主流 媒体 所 「 忽略 」 的 怪异 「 新闻 事件 」 。
23	据 其中 数百篇 该刊 新闻 的 作者 马克 · 米勒 所言 ， 这些 新闻 100% 是 虚构 的 。
24	不过 内容 虽然 荒诞不经 ， 世界 新闻 周报 的 新闻 内容 仍然 严格 遵循 新闻 报导 格式 ， 有 报导 日期 、 新闻 来源 、 专家 说法 等等 新闻 常见 用语 。
25	该刊 编辑 告诉 米勒 ， 他 写 的 新闻 表面 上 必须 「 看起来 有 这么 一回事 」 ， 因为 他们 必须 同时 满足 一半 认真 的 读者 ， 与 另一半 纯粹 把 这些 新闻 当 笑话 看 的 读者 。
26	一位 编辑 受访 时 曾 回忆 他 写过 的 一个 「 新闻 」 ： 「 一个人 节食 到 太 饿 了 ， 以致于 拿着 斧头 追着 侏儒 跑 ， 因为 他 把 侏儒 看成 了 鸡 」 ， 虽然 完全 是 虚构 的 ， 可是 必须 写成 似乎 有 那么回事 。
27	在 2004 年 以前 ， 《 世界 新闻 周报 》 从不 公开 怀疑 自己 报导 的 真实性 。
28	不过 2004 年 开始 ， 该刊 开始 加注 警语 ： 「 为了 娱乐 起见 ， 请 读者 暂时 抛开 自己 的 不信任 」 。
29	由于 《 世界 新闻 周报 》 的 新闻 「 看起来 有 这么 一回事 」 ， 有时 会 导致 了 不明就里 的 中文 媒体 引用 报导 ， 成为 网络 谣言 ， 特别 是 关于 外星人 飞碟 的 假 报导 。
30	其中 最 著名 的 就是 「 木乃伊 怀孕 」 的 新闻 。
31	该 新闻 表示 一个 出土 的 木乃伊 响应 了 博物馆 看守人 「 爱 的 呼唤 」 ， 甚至 怀 了 看守人 的 孩子 。
32	此 新闻 历经 了 香港 《 文汇报 》 与 中国 新浪网 的 报导 与 大量 信件 转寄 ， 流传 甚广 ， 被 评为 「 2002 年 十大 假 新闻 」 之一 。
33	该 新闻 直到 2012 年 仍 为 凤凰网 所 引用 。
34	《 大纪元 时报 》 引用 报导 ， NASA 早 在 1993 年 就 拍 到 一张 「 宇宙 天国 」 的 照片 。
35	据传 这张 黑暗 中 散发 璀璨 光芒 的 天国 城市 照 ， 是 16 年前 NASA 通过 哈伯 望远镜 所 摄得 ， 不但 引起 美国 前 总统 柯林顿 的 兴趣 ， 已故 教宗 若望 · 保禄 二世 还 曾 请求 看 照片 。
36	《 大纪元 时报 》 引用 报导 ， 1995 年 一位 美国 天文 学家 克芬德 · 路丁 博士 公布 了 他 的 惊人 发现 ， 声称 他 在 观察 火星 时 ， 竟 意外 地 看到 有 4 架 「 二战 」 时期 失踪 的 美国 轰炸机 在 火星 空域 编队 飞行 。
37	《 大纪元 时报 》 引用 报导 ， 以 大篇幅 刊载 了 一张 在 巴格达 上空 的 照片 ， 照片 酷似 撒旦魔 狰狞 的 脸庞 。
38	该文 的 大 标题 为 撒旦魔 的 脸庞 出现 在 伊拉克 。
39	该文 右下角 特意 同时 刊登 伊拉克 前 总统 萨达姆 的 照片 。
40	《 大纪元 时报 》 引用 报导 ， NASA 拍到 一张 地球 卫星 云图 ， 上面 惊现 邪恶 的 撒旦 脸孔 ， 这张 脸 整整 覆盖 了 半颗 地球 ， 龇牙裂嘴 的 表情 更 吓坏 许多 人 ， 虽然 NASA 坚称 一切 纯属 巧合 ， 但 许多 专家 和 独立 观测员 一致 认为 ， 这是 世界 末日 即将 来临 的 强大 预兆 ！
41	尽管 当局 认为 照片 不具 任何 意义 ， 前 美国 总统 柯林顿 仍 要求 把 照片 复制 给 葛培理 牧师 、 教宗 若望 保禄 二世 等 具 影响力 的 宗教 人物 。
42	《 人民报 》 、 《 大纪元 时报 》 、 新唐人 电视 引用 报导 ， 在 拿破仑 头骨 上 发现 被 外星人 植入 的 芯片 ， 该 芯片 的 制造 技术 现代人 还 达 不到 ， 只有 外星人 可以 制造 出来 。 于是 引起 轩然大波 。
43	俄罗斯 应用 飞碟学 学会 会长 、 俄罗斯 科学院 院士 弗拉季米尔 ． 阿扎扎 称 ， 法国 科学家 曾 对 拿破仑 的 遗骸 进行 过 秘密 检查 ， 结果 竟 在 拿破仑 头骨 中 发现 了 一枚 无法 解释 的 神秘 芯片 。
44	《 大纪元 时报 》 引用 报导 ， 1987 年 ， 前 苏联 科学家 公布 了 一条 十分 惊人 的 消息 ， 在 月球 背向 地球 一面 的 火山口 中 ， 停放 着 一架 美国 二战 时期 的 重型 轰炸机 。
45	这个 消息 是 前 苏联 科学家 从 人造 卫星 发回 的 一组 照片 得知 的 。
46	据 照片 显示 ， 这 架飞机 的 机身 和 机翼 上 有 明显 的 美国 空军 标志 ， 飞机 的 有些 地方 已 被 陨石 破坏 ， 但 机体 依然 完好 。
47	然而 ， 1988 年 7 月 ， 这架 飞机 竟然 从 月球山 神秘 地 消失 了 ， 令 科学家 们 大惑不解 。
48	环球网 引用 报导 ， 约瑟夫 · 肯尼迪 在 20 世纪 30 年代 曾任 驻 英国 大使 时 ， 曾 拒绝 为 500 名 被 送 进 纳粹 死亡 集中营 的 犹太人 派发 签证 ， 因而 遭到 犹太人 的 诅咒 。
49	《 大纪元 时报 》 、 《 自由 时报 》 引用 报导 ， 据 美国 世界 新闻 周报 报导 ， 传 恐怖 首脑 宾拉登 下令 八千名 身染 艾滋 的 美女 ， 专门 在 夜总会 和 酒吧 勾引 美国 大兵 ， 以 传播 世纪 绝症 给 他们 ， 以 削弱 美军 战力 。
50	《 时代 商报 》 引用 报导 ， 美国 总统 布什 因为 美国 国债 数字 庞大 ， 要 把 夏威夷 卖 给 日本 还债 ， 新闻 并 置于 该报 的 头版 ， 许多 网络 媒体 也 跟进 报导 。
51	新华网 、 《 东森 新闻 报 》 、 中央 电视台 网站 等 引用 报导 ， 形容 了 美国 白宫 安全 官员 开除 了 一 年轻 女 实习生 ， 因为 她 进入 白宫 引诱 布什总统 ， 而 幕后 的 操作者 可能 是 美国 民主党 。

### The annotator's annotation, run 1

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / newspaper
            :name (s1n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
        :ARG2 (s1x / 小报
            :quant 1
            :unit (s1u / 份)
            :mod (s1m / 超市)
            :place (s1c / country
                :name (s1n2 / name :op1 "美国"))
            :ARG0-of (s1b / 停止-01
                :ARG1 (s1d / 发行-01)
                :mod (s1e / 已经)
                :aspect performance))
        :aspect state)
    :op2 (s1f / 闻名-01
        :ARG0 s1p
        :manner (s1g / 报导-01
            :ARG1 (s1h / and
                :op1 (s1j / 奇闻轶事)
                :op2 (s1k / 传奇
                    :mod (s1l / 都会))
                :op3 (s1o / 新闻
                    :mod (s1q / 恶搞)))
            :aspect habitual)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / 综合-01
    :ARG0 (s2p / 周报
        :mod (s2m / 该))
    :ARG1 (s2b / and
        :op1 (s2n / 新闻
            :ARG0-of (s2q / 奇怪-01
                :aspect state)
            :mod (s2r / 各式各样))
        :op2 (s2s / 专栏))
    :ARG1-of (s2t / have-reason-91
        :ARG2 (s2u / 未经-01
            :ARG0 (s2v / 内容
                :quant (s2w / 许多)
                :part-of s2b)
            :ARG1 (s2x / 程序
                :topic (s2y / 查证-01
                    :ARG1 (s2z / 新闻))
                :mod (s2k / 一般))
            :mod (s2l / 都)
            :aspect state))
    :aspect performance)

# ::snt 3
# sentence level graph:
(s3a / 拥有-01
    :ARG0 (s3p / 周报
        :mod (s3m / 该))
    :ARG1 (s3t / 节目
        :quant 1
        :unit (s3u / 个)
        :mod (s3v / 电视)
        :ARG1-of (s3w / 属-01
            :ARG0 s3p))
    :mod (s3x / 也)
    :temporal (s3y / 曾经)
    :manner (s3z / 短暂)
    :aspect performance)

# ::snt 4
# sentence level graph:
(s4a / but-91
    :ARG1 (s4b / 停刊-01
        :ARG0 (s4p / 纸本
            :possessor (s4n / newspaper
                :name (s4n1 / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
        :mod (s4c / 已经)
        :temporal (s4d / 目前)
        :aspect state)
    :ARG2 (s4e / 继续-01
        :ARG1 (s4f / 发行-01
            :ARG1 (s4g / 网络版))
        :mod (s4h / 仍)
        :aspect process))

# ::snt 5
# sentence level graph:
(s5a / have-reason-91
    :ARG1 (s5b / 称为-01
        :ARG1 (s5p / 周报
            :mod (s5m / 该))
        :ARG2 (s5q / 报纸
            :ARG1-of (s5r / have-degree-91
                :ARG2 (s5s / 创意)
                :ARG3 (s5t / 最))
            :place (s5u / 上
                :op1 (s5v / 历史
                    :mod (s5w / country
                        :name (s5n / name :op1 "美国")))))
        :aspect performance)
    :ARG2 (s5x / 荒诞不经-01
        :ARG0 (s5y / 内容
            :possessor (s5z / thing :refer-person 3rd :refer-number singular))
        :aspect state))

# ::snt 6
# sentence level graph:
(s6a / 创刊-01
    :ARG0 (s6p / newspaper
        :name (s6n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :temporal (s6d / date-entity :year 1979)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7a / have-reason-91
    :ARG1 (s7b / consecutive
        :op1 (s7c / 创立-01
            :ARG0 (s7p / individual-person
                :name (s7n / name :op1 "格内洛索" :op2 "·" :op3 "波普")
                :ARG1-of (s7q / identity-91
                    :ARG2 (s7r / 人
                        :ARG0-of (s7s / 创始-00))))
            :ARG1 (s7t / newspaper
                :name (s7n2 / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")
                :mod (s7u / 版面
                    :mod (s7v / 黑白)))
            :purpose (s7w / 运用-01
                :ARG0 s7p
                :ARG1 (s7x / 印刷机
                    :mod (s7y / 黑白)
                    :ARG1-of (s7z / 遗留-01))
                :manner (s7k / 充分))
            :aspect performance)
        :op2 (s7d / 容纳-01
            :ARG0 s7t
            :ARG1 (s7e / 文章
                :mod (s7f / 那些)
                :ARG0-of (s7g / 符合-01
                    :ARG1 (s7h / 标准
                        :possessor (s7i / newspaper
                            :name (s7n3 / name :op1 "《" :op2 "国家" :op3 "询问" :op4 "报" :op5 "》")))
                    :polarity -))
            :aspect performance))
    :ARG2 (s7j / 改为-01
        :ARG0 s7i
        :ARG1 (s7l / 版面
            :mod (s7m / 黑白))
        :ARG2 (s7o / 版面
            :mod (s7v2 / 彩色))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8a / 成为-01
    :ARG0 (s8p / 印刷
        :mod (s8m / 黑白))
    :ARG1 (s8q / 特色
        :possessor (s8r / 刊
            :mod (s8s / 该)))
    :mod (s8t / 也)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9a / 达到-01
    :ARG0 (s9p / 发行量
        :possessor (s9n / newspaper
            :name (s9n1 / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
    :ARG1 (s9q / 份
        :quant 1200000)
    :temporal (s9d / date-entity :era 1980)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10a / but-91
    :ARG1 (s10b / 跌-01
        :ARG0 (s10p / 发行量
            :possessor (s10q / 刊
                :mod (s10r / 该)))
        :ARG1 (s10s / 份
            :quant 83000)
        :mod (s10t / 已经)
        :temporal (s10u / 至
            :op1 (s10d / date-entity :year 2007))
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11a / but-91
    :ARG1 (s11b / 停止-01
        :ARG0 (s11p / company
            :name (s11n / name :op1 "美国" :op2 "媒体" :op3 "公司")
            :ARG1-of (s11q / have-rel-role-91
                :ARG2 (s11r / newspaper
                    :name (s11n2 / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
                :ARG3 (s11s / 母公司)))
        :ARG1 (s11c / 发行-01
            :ARG1 s11r)
        :temporal (s11d / date-entity :year 2007 :month 7)
        :aspect performance)
    :ARG2 (s11e / 继续-01
        :ARG1 (s11f / 生存-01
            :ARG0 (s11g / 网络版
                :part-of (s11h / 周报)))
        :mod (s11i / 仍)
        :aspect process))

# ::snt 12
# sentence level graph:
(s12a / but-91
    :ARG1 (s12b / 宣称-01
        :ARG0 (s12p / newspaper
            :name (s12n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
        :ARG1 (s12c / 真实-01
            :ARG0 (s12d / 报导
                :possessor (s12e / person :refer-person 3rd :refer-number plural)
                :mod (s12f / 都))
            :quote s12b
            :aspect state)
        :aspect performance)
    :ARG2 (s12g / 为-02
        :ARG0 (s12h / 报导
            :quant (s12i / 大部分))
        :ARG1 (s12j / 目的
            :ARG1-of (s12k / identity-91
                :ARG2 (s12l / 博君一笑)))
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13b / exist-91
        :ARG1 (s13c / 题材
            :ARG1-of (s13d / 报导-01
                :ARG0 (s13p / person :refer-person 3rd :refer-number plural)
                :frequency (s13e / 经常)
                :aspect habitual))
        :ARG2 (s13f / and
            :op1 (s13g / 外星人)
            :op2 (s13h / 航天员
                :mod (s13i / 古代))
            :op3 (s13j / 旅行
                :mod (s13k / 时间))
            :op4 (s13l / 大脚)
            :op5 (s13m / 欧帕兹)
            :op6 (s13o / 等))
        :aspect state)
    :op2 (s13q / 创造-01
        :ARG0 s13p
        :ARG1 (s13r / 人物
            :quant (s13s / 一些)
            :mod (s13t / 虚拟)
            :ARG0-of (s13u / 出现-01
                :place (s13v / 中
                    :op1 (s13w / 新闻))
                :mod (s13x / 重复))
            :example (s13y / and
                :op1 (s13z / 男孩
                    :mod (s13k2 / 蝙蝠))
                :op2 (s13l2 / 外星人
                    :name (s13n / name :op1 "P" :op2 "'" :op3 "Lod"))
                :op3 (s13o2 / 等)))
        :mod (s13m2 / 甚至)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14a / 算-01
    :ARG1 (s14b / 活动
        :mod (s14c / 外星人)
        :place (s14d / planet
            :name (s14n / name :op1 "地球"))
        :ARG1-of (s14e / have-degree-91
            :ARG2 (s14f / 最大宗)
            :ARG3 (s14g / 最))
        :part-of (s14h / 其中))
    :aspect state)

# ::snt 15
# sentence level graph:
(s15a / and
    :op1 (s15b / 指-01
        :ARG1 (s15c / 有-01
            :ARG0 (s15p / individual-person
                :name (s15n / name :op1 "希拉里" :op2 "·" :op3 "克林顿")
                :ARG1-of (s15q / identity-91
                    :ARG2 (s15r / 夫人
                        :ARG1-of (s15s / have-degree-91
                            :ARG2 (s15t / 第一)
                            :ARG3 (s15u / 最))
                        :mod (s15v / 前)
                        :place (s15w / country
                            :name (s15n2 / name :op1 "美国")))))
            :ARG1 (s15x / 关系
                :mod (s15y / 暧昧)
                :ARG1-of (s15z / have-rel-role-91
                    :ARG2 (s15k / 外星人
                        :name (s15n3 / name :op1 "P" :op2 "'" :op3 "Lod"))))
            :quote s15b
            :aspect state)
        :mod (s15m / 就)
        :aspect performance)
    :op2 (s15d / 领养-00
        :ARG0 s15p
        :ARG1 (s15e / 宝宝
            :mod (s15f / 外星))
        :temporal (s15g / 后来)
        :mod (s15h / 还)
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16b / 报导-01
        :ARG0 (s16p / 刊
            :mod (s16m / 该))
        :ARG1 (s16c / 支持-01
            :ARG0 (s16d / 外星人)
            :ARG1 (s16e / individual-person
                :name (s16n / name :op1 "布什"))
            :purpose (s16f / 当-01
                :ARG0 s16e
                :ARG1 (s16g / 总统))
            :quote s16b
            :aspect state)
        :temporal (s16h / 时
            :op1 (s16i / 总统大选
                :temporal (s16j / date-entity :year 2000)))
        :aspect performance)
    :op2 (s16k / 注销-01
        :ARG0 s16p
        :ARG1 (s16l / 照片
            :mod (s16o / 合成)
            :topic (s16q / 握手-01
                :ARG0 (s16r / 方
                    :mod (s16s / 双))))
        :mod (s16t / 还)
        :aspect performance)
    :op3 (s16u / 指-01
        :ARG0 s16p
        :ARG1 (s16v / 靠-01
            :ARG0 (s16w / individual-person
                :name (s16n2 / name :op1 "柯林顿"))
            :ARG1 (s16x / 背书
                :possessor (s16y / 外星人))
            :purpose (s16z / 当选-01
                :ARG0 s16w)
            :temporal (s16k2 / date-entity :year 1992)
            :mod (s16l2 / 也)
            :quote s16u)
        :mod (s16m2 / 甚至)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17a / but-91
    :ARG1 (s17b / 荒唐-01
        :ARG0 (s17c / 内容
            :possessor (s17d / 周报))
        :aspect state)
    :ARG2 (s17e / 有-01
        :ARG0 (s17f / 编辑
            :possessor (s17g / thing :refer-person 3rd :refer-number singular))
        :ARG1 (s17h / 能力
            :topic (s17i / 点出-01
                :ARG0 s17f
                :ARG1 (s17j / and
                    :op1 (s17k / 荒谬)
                    :op2 (s17l / 可笑)
                    :mod-of (s17m / 新闻
                        :ARG0-of (s17n / 真实-01)))
                :place (s17o / 标题)))
        :mod (s17p / 也)
        :aspect state))

# ::snt 18
# sentence level graph:
(s18a / 刊登-01
    :ARG0 (s18p / thing :refer-person 3rd :refer-number singular)
    :ARG1 (s18q / 新闻
        :quant 1
        :unit (s18r / 篇)
        :ARG1-of (s18s / identity-91
            :ARG2 (s18t / 复制-01
                :ARG0 (s18u / country
                    :name (s18n / name :op1 "苏联"))
                :ARG1 (s18v / individual-person
                    :name (s18n2 / name :op1 "希特勒")
                    :quant 10000))))
    :place (s18w / 位置
        :ARG0-of (s18x / 显著-01))
    :temporal (s18y / 时
        :op1 (s18z / 争论-01
            :ARG0 (s18k / 全世界)
            :ARG1 (s18l / 问题
                :mod (s18m / 道德)
                :topic (s18o / 复制人))))
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19a / 报导-01
    :ARG0 (s19p / person :refer-person 3rd :refer-number plural)
    :ARG1 (s19q / 新闻
        :quant 1
        :unit (s19r / 篇)
        :ARG1-of (s19s / identity-91
            :ARG2 (s19t / 买通-01
                :ARG0 (s19u / country
                    :name (s19n / name :op1 "美国"))
                :ARG1 (s19v / 外星人
                    :ARG0-of (s19w / 追杀-01
                        :ARG1 (s19x / individual-person
                            :name (s19n2 / name :op1 "宾拉登")))))))
    :purpose (s19y / 讽刺-01
        :ARG0 s19p
        :ARG1 (s19z / 政策
            :mod (s19k / 外交)
            :possessor s19u))
    :mod (s19l / 也)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20a / 贴到-01
    :ARG0 (s20p / 者
        :ARG0-of (s20q / 好事-01))
    :ARG1 (s20r / 墙
        :part-of (s20s / 记者团
            :part-of (s20t / government-organization
                :name (s20n / name :op1 "美国" :op2 "参议院"))))
    :ARG2 (s20u / 新闻
        :quant 1
        :unit (s20v / 篇)
        :possessor (s20w / 刊
            :mod (s20x / 该))
        :ARG1-of (s20y / identity-91
            :ARG2 (s20z / identity-91
                :ARG1 (s20k / 参议员
                    :quant 12
                    :unit (s20l / 位)
                    :mod (s20m / country
                        :name (s20n2 / name :op1 "美国")))
                :ARG2 (s20o / 外星人))))
    :mod (s20t2 / 甚至)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / 批评-01
    :ARG0 (s21p / 记者
        :quant (s21q / 某些))
    :ARG1 (s21r / 少算-01
        :ARG0 (s21s / 新闻
            :mod (s21t / 该))
        :ARG1 (s21u / 外星人
            :quant 34
            :unit (s21v / 个)
            :place (s21w / 中
                :op1 (s21x / 参议院)))
        :mod (s21y / 至少)
        :quote s21a
        :aspect performance)
    :manner (s21z / 开玩笑-01)
    :aspect performance)

# ::snt 22
# sentence level graph:
(s22a / but-91
    :ARG1 (s22b / 转向-01
        :ARG0 (s22c / 小报
            :mod (s22d / 八卦)
            :mod (s22e / 其他))
        :ARG1 (s22f / 报导-01
            :ARG0 s22c
            :ARG1 (s22g / and
                :op1 (s22h / 隐私
                    :mod (s22i / 名人))
                :op2 (s22j / 八卦)))
        :manner (s22k / 纷纷)
        :aspect process)
    :ARG2 (s22l / 坚持-01
        :ARG0 (s22m / newspaper
            :name (s22n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
        :ARG1 (s22o / 报导-01
            :ARG0 s22m
            :ARG1 (s22p / 事件
                :mod (s22q / 新闻)
                :mod (s22r / 怪异)
                :mod (s22s / 这些)
                :ARG1-of (s22t / 忽略-01
                    :ARG0 (s22u / 媒体
                        :mod (s22v / 主流)))))
        :mod (s22w / 只有)
        :mod (s22x / 仍)
        :aspect process))

# ::snt 23
# sentence level graph:
(s23a / 虚构-01
    :ARG1 (s23b / 新闻
        :mod (s23c / 这些)
        :quant (s23d / 100%))
    :source (s23e / 作者
        :ARG1-of (s23f / identity-91
            :ARG2 (s23g / individual-person
                :name (s23n / name :op1 "马克" :op2 "·" :op3 "米勒")))
        :ARG0-of (s23h / 写-01
            :ARG1 (s23i / 新闻
                :quant (s23j / 数百篇)
                :possessor (s23k / 刊
                    :mod (s23l / 该))))
        :ARG0-of (s23m / 言-01))
    :aspect state)

# ::snt 24
# sentence level graph:
(s24a / but-91
    :ARG1 (s24b / 荒诞不经-01
        :ARG0 (s24c / 内容)
        :aspect state)
    :ARG2 (s24d / 遵循-01
        :ARG0 (s24e / 内容
            :mod (s24f / 新闻)
            :possessor (s24g / newspaper
                :name (s24n / name :op1 "世界" :op2 "新闻" :op3 "周报")))
        :ARG1 (s24h / 格式
            :mod (s24i / 报导)
            :mod (s24j / 新闻))
        :manner (s24k / 严格)
        :mod (s24l / 仍然)
        :ARG0-of (s24m / 有-01
            :ARG1 (s24o / and
                :op1 (s24p / 日期
                    :mod (s24q / 报导))
                :op2 (s24r / 来源
                    :mod (s24s / 新闻))
                :op3 (s24t / 说法
                    :mod (s24u / 专家))
                :op4 (s24v / 等等))
            :aspect state)
        :aspect state))

# ::snt 25
# sentence level graph:
(s25a / 告诉-01
    :ARG0 (s25p / 编辑
        :mod (s25q / 刊
            :mod (s25r / 该)))
    :ARG2 (s25s / individual-person
        :name (s25n / name :op1 "米勒"))
    :ARG1 (s25t / 必须-01
        :ARG0 (s25u / 新闻
            :ARG1-of (s25v / 写-01
                :ARG0 s25s))
        :ARG1 (s25w / 看起来-01
            :ARG1 (s25x / 有-01
                :ARG1 (s25y / 一回事)))
        :manner (s25z / 表面)
        :ARG1-of (s25k / have-reason-91
            :ARG2 (s25l / 满足-01
                :ARG0 (s25m / person :refer-person 3rd :refer-number plural)
                :ARG1 (s25o / and
                    :op1 (s25o1 / 读者
                        :quant (s25o2 / 一半)
                        :ARG0-of (s25o3 / 认真-01))
                    :op2 (s25o4 / 读者
                        :quant (s25o5 / 另一半)
                        :ARG0-of (s25o6 / 看-01
                            :ARG1 (s25o7 / 新闻)
                            :ARG2 (s25o8 / 笑话))))
                :temporal (s25o9 / 同时)))
        :quote s25a
        :aspect state)
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26a / 回忆-01
    :ARG0 (s26p / 编辑
        :quant 1
        :unit (s26q / 位))
    :ARG1 (s26r / 新闻
        :quant 1
        :unit (s26s / 个)
        :ARG1-of (s26t / 写-01
            :ARG0 s26p)
        :ARG1-of (s26u / identity-91
            :ARG2 (s26v / have-reason-91
                :ARG1 (s26w / 追-01
                    :ARG0 (s26x / 人
                        :quant 1
                        :ARG0-of (s26y / 节食-01))
                    :ARG1 (s26z / 侏儒)
                    :instrument (s26k / 斧头)
                    :quote s26a)
                :ARG2 (s26l / 看成-01
                    :ARG0 s26x
                    :ARG1 s26z
                    :ARG2 (s26m / 鸡)))))
    :concession (s26o / 虚构-01
        :ARG1 s26r
        :mod (s26q2 / 完全))
    :temporal (s26t2 / 时
        :op1 (s26u2 / 受访-01
            :ARG0 s26p))
    :mod (s26v2 / 曾)
    :aspect performance)

# ::snt 27
# sentence level graph:
(s27a / 怀疑-01
    :ARG0 (s27p / newspaper
        :name (s27n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :ARG1 (s27q / 真实性
        :possessor (s27r / 报导-01
            :ARG0 s27p))
    :polarity -
    :manner (s27s / 公开)
    :temporal (s27t / 以前
        :op1 (s27u / date-entity :year 2004))
    :aspect habitual)

# ::snt 28
# sentence level graph:
(s28a / but-91
    :ARG1 (s28b / 开始-01
        :ARG0 (s28c / 刊
            :mod (s28d / 该))
        :ARG1 (s28e / 加注-01
            :ARG0 s28c
            :ARG1 (s28f / 警语
                :ARG1-of (s28g / identity-91
                    :ARG2 (s28h / 抛开-01
                        :ARG0 (s28i / 读者)
                        :ARG1 (s28j / 不信任
                            :possessor s28i)
                        :temporal (s28k / 暂时)
                        :purpose (s28l / 娱乐-01)))))
        :temporal (s28m / date-entity :year 2004)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29a / have-reason-91
    :ARG1 (s29b / 导致-01
        :ARG0 (s29c / 新闻
            :possessor (s29d / newspaper
                :name (s29n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
        :ARG1 (s29e / 引用-01
            :ARG0 (s29f / 媒体
                :mod (s29g / 中文)
                :ARG0-of (s29h / 不明就里-01))
            :ARG1 (s29i / 报导)
            :ARG0-of (s29j / 成为-01
                :ARG1 (s29k / 谣言
                    :mod (s29l / 网络)
                    :topic (s29m / 报导
                        :mod (s29o / 假)
                        :topic (s29p / 飞碟
                            :mod (s29q / 外星人)))))
            :frequency (s29r / 有时))
        :aspect habitual)
    :ARG2 (s29s / 看起来-01
        :ARG1 (s29t / 有-01
            :ARG1 (s29u / 一回事))))

# ::snt 30
# sentence level graph:
(s30a / identity-91
    :ARG1 (s30b / 新闻
        :ARG1-of (s30c / have-degree-91
            :ARG2 (s30d / 著名)
            :ARG3 (s30e / 最))
        :part-of (s30f / 其中))
    :ARG2 (s30g / 新闻
        :topic (s30h / 怀孕-01
            :ARG0 (s30i / 木乃伊)))
    :aspect state)

# ::snt 31
# sentence level graph:
(s31a / 表示-01
    :ARG0 (s31b / 新闻
        :mod (s31c / 该))
    :ARG1 (s31d / and
        :op1 (s31e / 响应-01
            :ARG0 (s31f / 木乃伊
                :quant 1
                :unit (s31g / 个)
                :ARG1-of (s31h / 出土-01))
            :ARG1 (s31i / 呼唤
                :mod (s31j / 爱)
                :possessor (s31k / 看守人
                    :mod (s31l / 博物馆)))
            :quote s31a)
        :op2 (s31m / 怀-01
            :ARG0 s31f
            :ARG1 (s31n / 孩子
                :possessor s31k)
            :mod (s31o / 甚至)
            :quote s31a))
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32b / 历经-01
        :ARG0 (s32c / 新闻
            :mod (s32d / 此))
        :ARG1 (s32e / and
            :op1 (s32f / 报导-01
                :ARG0 (s32g / and
                    :op1 (s32h / newspaper
                        :name (s32n / name :op1 "《" :op2 "文汇报" :op3 "》")
                        :place (s32i / country-region
                            :name (s32n2 / name :op1 "香港")))
                    :op2 (s32j / company
                        :name (s32n3 / name :op1 "新浪网")
                        :place (s32k / country
                            :name (s32n4 / name :op1 "中国")))))
            :op2 (s32l / 转寄-00
                :ARG1 (s32m / 信件
                    :quant (s32o / 大量))))
        :aspect performance)
    :op2 (s32p / 流传-01
        :ARG0 s32c
        :manner (s32q / 甚广)
        :aspect process)
    :op3 (s32r / 评为-01
        :ARG1 s32c
        :ARG2 (s32s / 新闻
            :ord (s32t / ordinal-entity :value 10)
            :mod (s32u / 假)
            :temporal (s32v / date-entity :year 2002)
            :part-of (s32w / 之一))
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33a / 引用-01
    :ARG0 (s33b / company
        :name (s33n / name :op1 "凤凰网"))
    :ARG1 (s33c / 新闻
        :mod (s33d / 该))
    :temporal (s33e / 直到
        :op1 (s33f / date-entity :year 2012))
    :mod (s33g / 仍)
    :aspect state)

# ::snt 34
# sentence level graph:
(s34a / 引用-01
    :ARG0 (s34b / newspaper
        :name (s34n / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s34c / 报导-01
        :ARG1 (s34d / 拍到-01
            :ARG0 (s34e / government-organization
                :name (s34n2 / name :op1 "NASA"))
            :ARG1 (s34f / 照片
                :quant 1
                :unit (s34g / 张)
                :topic (s34h / 天国
                    :mod (s34i / 宇宙)))
            :temporal (s34j / date-entity :year 1993)
            :mod (s34k / 就)
            :quote s34a
            :aspect performance))
    :aspect performance)

# ::snt 35
# sentence level graph:
(s35a / 据传-01
    :ARG1 (s35b / and
        :op1 (s35c / 摄得-01
            :ARG0 (s35d / government-organization
                :name (s35n / name :op1 "NASA"))
            :ARG1 (s35e / 照
                :mod (s35f / 城市
                    :mod (s35g / 天国))
                :mod (s35h / 这张)
                :ARG0-of (s35i / 散发-01
                    :ARG1 (s35j / 光芒
                        :mod (s35k / 璀璨))
                    :place (s35l / 中
                        :op1 (s35m / 黑暗))))
            :medium (s35o / 望远镜
                :name (s35n2 / name :op1 "哈伯"))
            :temporal (s35p / 前
                :op1 (s35q / temporal-quantity :quant 16 :unit (s35r / 年)))
            :quote s35a
            :aspect performance)
        :op2 (s35s / 引起-01
            :ARG0 s35e
            :ARG1 (s35t / 兴趣
                :possessor (s35u / individual-person
                    :name (s35n3 / name :op1 "柯林顿")
                    :ARG1-of (s35v / identity-91
                        :ARG2 (s35w / 总统
                            :mod (s35x / 前)
                            :place (s35y / country
                                :name (s35n4 / name :op1 "美国"))))))
            :quote s35a
            :aspect performance)
        :op3 (s35z / 请求-01
            :ARG0 (s35k2 / individual-person
                :name (s35n5 / name :op1 "若望" :op2 "·" :op3 "保禄" :op4 "二世")
                :ARG1-of (s35l2 / identity-91
                    :ARG2 (s35m2 / 教宗
                        :mod (s35o2 / 已故))))
            :ARG1 (s35p2 / 看-01
                :ARG0 s35k2
                :ARG1 s35e)
            :mod (s35q2 / 还)
            :temporal (s35r2 / 曾)
            :quote s35a
            :aspect performance))
    :aspect state)

# ::snt 36
# sentence level graph:
(s36a / 引用-01
    :ARG0 (s36b / newspaper
        :name (s36n / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s36c / 报导
        :ARG1-of (s36d / identity-91
            :ARG2 (s36e / 公布-01
                :ARG0 (s36f / individual-person
                    :name (s36n2 / name :op1 "克芬德" :op2 "·" :op3 "路丁" :op4 "博士")
                    :ARG1-of (s36g / identity-91
                        :ARG2 (s36h / 学家
                            :mod (s36i / 天文)
                            :quant 1
                            :unit (s36j / 位)
                            :place (s36k / country
                                :name (s36n3 / name :op1 "美国")))))
                :ARG1 (s36l / 发现
                    :possessor s36f
                    :mod (s36m / 惊人))
                :temporal (s36o / date-entity :year 1995)
                :quote s36a
                :aspect performance)))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37a / 引用-01
    :ARG0 (s37b / newspaper
        :name (s37n / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s37c / 报导-01
        :ARG1 (s37d / 刊载-01
            :ARG0 s37b
            :ARG1 (s37e / 照片
                :quant 1
                :unit (s37f / 张)
                :place (s37g / 上空
                    :op1 (s37h / city
                        :name (s37n2 / name :op1 "巴格达")))
                :ARG0-of (s37i / 酷似-01
                    :ARG1 (s37j / 脸庞
                        :mod (s37k / 狰狞)
                        :possessor (s37l / 撒旦魔))))
            :manner (s37m / 篇幅
                :mod (s37o / 大))
            :aspect performance))
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38a / 为-02
    :ARG0 (s38b / 标题
        :mod (s38c / 大)
        :possessor (s38d / 该文))
    :ARG1 (s38e / 出现-01
        :ARG0 (s38f / 脸庞
            :possessor (s38g / 撒旦魔))
        :place (s38h / country
            :name (s38n / name :op1 "伊拉克")))
    :aspect state)

# ::snt 39
# sentence level graph:
(s39a / 刊登-01
    :ARG0 (s39b / 该文)
    :ARG1 (s39c / 照片
        :possessor (s39d / individual-person
            :name (s39n / name :op1 "萨达姆")
            :ARG1-of (s39e / identity-91
                :ARG2 (s39f / 总统
                    :mod (s39g / 前)
                    :place (s39h / country
                        :name (s39n2 / name :op1 "伊拉克"))))))
    :place (s39i / 右下角
        :part-of s39b)
    :manner (s39j / 特意)
    :temporal (s39k / 同时)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40a / 引用-01
    :ARG0 (s40b / newspaper
        :name (s40n / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s40c / 报导-01
        :ARG1 (s40d / and
            :op1 (s40e / 拍到-01
                :ARG0 (s40f / government-organization
                    :name (s40n2 / name :op1 "NASA"))
                :ARG1 (s40g / 云图
                    :quant 1
                    :unit (s40h / 张)
                    :mod (s40i / 卫星)
                    :topic (s40j / planet
                        :name (s40n3 / name :op1 "地球"))
                    :ARG0-of (s40k / 惊现-01
                        :ARG1 (s40l / 脸孔
                            :mod (s40m / 撒旦)
                            :ARG0-of (s40o / 邪恶-01))))
                :quote s40a
                :aspect performance)
            :op2 (s40p / 覆盖-01
                :ARG0 (s40q / 脸
                    :mod (s40r / 这张))
                :ARG1 (s40s / 地球
                    :quant (s40t / 半颗))
                :mod (s40u / 整整)
                :quote s40a
                :aspect performance)
            :op3 (s40v / 吓坏-01
                :ARG0 (s40w / 表情
                    :ARG0-of (s40x / 龇牙裂嘴-01))
                :ARG1 (s40y / 人
                    :quant (s40z / 许多))
                :mod (s40k2 / 更)
                :quote s40a
                :aspect performance)))
    :concession (s40l2 / 坚称-01
        :ARG0 s40f
        :ARG1 (s40m2 / 纯属-01
            :ARG0 (s40o2 / 一切)
            :ARG1 (s40p2 / 巧合)
            :quote s40l2)
        :aspect performance)
    :ARG1-of (s40q2 / but-91
        :ARG2 (s40r2 / 认为-02
            :ARG0 (s40s2 / and
                :op1 (s40t2 / 专家
                    :quant (s40u / 许多))
                :op2 (s40v2 / 观测员
                    :mod (s40w2 / 独立)))
            :ARG1 (s40x2 / 预兆
                :mod (s40y2 / 强大)
                :ARG1-of (s40z2 / identity-91
                    :ARG2 (s40a2 / 来临-01
                        :ARG0 (s40b2 / 末日
                            :mod (s40c2 / 世界))
                        :mod (s40d2 / 即将)))
                :quote s40r2)
            :manner (s40e2 / 一致)
            :aspect performance))
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41a / 要求-02
    :ARG0 (s41b / individual-person
        :name (s41n / name :op1 "柯林顿")
        :ARG1-of (s41c / identity-91
            :ARG2 (s41d / 总统
                :mod (s41e / 前)
                :place (s41f / country
                    :name (s41n2 / name :op1 "美国")))))
    :ARG1 (s41g / 人物
        :mod (s41h / 宗教)
        :ARG0-of (s41i / 具-01
            :ARG1 (s41j / 影响力))
        :example (s41k / and
            :op1 (s41l / individual-person
                :name (s41n3 / name :op1 "葛培理" :op2 "牧师"))
            :op2 (s41m / individual-person
                :name (s41n4 / name :op1 "教宗" :op2 "若望" :op3 "保禄" :op4 "二世"))
            :op3 (s41o / 等)))
    :ARG2 (s41p / 复制-01
        :ARG1 (s41q / 照片))
    :concession (s41r / 认为-02
        :ARG0 (s41s / 当局)
        :ARG1 (s41t / 具-01
            :ARG0 s41q
            :ARG1 (s41u / 意义
                :quant (s41v / 任何))
            :polarity -
            :quote s41r))
    :mod (s41w / 仍)
    :aspect performance)

# ::snt 42
# sentence level graph:
(s42a / and
    :op1 (s42b / 引用-01
        :ARG0 (s42c / and
            :op1 (s42d / newspaper
                :name (s42n / name :op1 "《" :op2 "人民报" :op3 "》"))
            :op2 (s42e / newspaper
                :name (s42n2 / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
            :op3 (s42f / company
                :name (s42n3 / name :op1 "新唐人" :op2 "电视")))
        :ARG1 (s42g / 报导-01
            :ARG1 (s42h / 发现-01
                :ARG1 (s42i / 芯片
                    :ARG1-of (s42j / 植入-00
                        :ARG0 (s42k / 外星人))
                    :place (s42l / 上
                        :op1 (s42m / 头骨
                            :part-of (s42o / individual-person
                                :name (s42n4 / name :op1 "拿破仑")))))
                :quote s42b))
        :aspect performance)
    :op2 (s42p / and
        :op1 (s42q / 达到-01
            :ARG0 (s42r / 人
                :mod (s42s / 现代))
            :ARG1 (s42t / 技术
                :topic (s42u / 制造-01
                    :ARG1 s42i))
            :polarity -
            :mod (s42v / 还)
            :aspect state)
        :op2 (s42w / 可以-01
            :ARG0 (s42x / 外星人)
            :ARG1 (s42y / 制造-01
                :ARG0 s42x
                :ARG1 s42i)
            :mod (s42z / 只有)
            :aspect state))
    :op3 (s42k2 / 引起-01
        :ARG1 (s42l2 / 轩然大波)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43a / 称-01
    :ARG0 (s43b / individual-person
        :name (s43n / name :op1 "弗拉季米尔" :op2 "．" :op3 "阿扎扎")
        :ARG1-of (s43c / have-org-role-91
            :ARG2 (s43d / 学会
                :mod (s43e / 飞碟学)
                :mod (s43f / 应用)
                :place (s43g / country
                    :name (s43n2 / name :op1 "俄罗斯")))
            :ARG3 (s43h / 会长))
        :ARG1-of (s43i / have-org-role-91
            :ARG2 (s43j / academic-organization
                :name (s43n3 / name :op1 "俄罗斯" :op2 "科学院"))
            :ARG3 (s43k / 院士)))
    :ARG1 (s43l / consecutive
        :op1 (s43m / 进行-01
            :ARG0 (s43o / 科学家
                :place (s43p / country
                    :name (s43n4 / name :op1 "法国")))
            :ARG1 (s43q / 检查-01
                :ARG1 (s43r / 遗骸
                    :part-of (s43s / individual-person
                        :name (s43n5 / name :op1 "拿破仑")))
                :manner (s43t / 秘密))
            :temporal (s43u / 曾)
            :quote s43a)
        :op2 (s43v / 发现-01
            :ARG0 s43o
            :ARG1 (s43w / 芯片
                :quant 1
                :unit (s43x / 枚)
                :mod (s43y / 神秘)
                :ARG1-of (s43z / 解释-01
                    :polarity -))
            :place (s43k2 / 中
                :op1 (s43l2 / 头骨
                    :part-of s43s))
            :quote s43a))
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44a / 引用-01
    :ARG0 (s44b / newspaper
        :name (s44n / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s44c / 报导-01
        :ARG1 (s44d / 公布-01
            :ARG0 (s44e / 科学家
                :mod (s44f / 前)
                :place (s44g / country
                    :name (s44n2 / name :op1 "苏联")))
            :ARG1 (s44h / 消息
                :quant 1
                :unit (s44i / 条)
                :mod (s44j / 惊人)
                :ARG1-of (s44k / identity-91
                    :ARG2 (s44l / 停放-01
                        :ARG1 (s44m / 轰炸机
                            :quant 1
                            :unit (s44o / 架)
                            :mod (s44p / 重型)
                            :place (s44q / country
                                :name (s44n3 / name :op1 "美国"))
                            :temporal (s44r / 时期
                                :mod (s44s / 二战)))
                        :place (s44t / 中
                            :op1 (s44u / 火山口
                                :place (s44v / 一面
                                    :part-of (s44w / 月球)))))))
            :temporal (s44x / date-entity :year 1987)
            :quote s44a
            :aspect performance))
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45a / 得知-01
    :ARG0 (s45b / 科学家
        :mod (s45c / 前)
        :place (s45d / country
            :name (s45n / name :op1 "苏联")))
    :ARG1 (s45e / 消息
        :mod (s45f / 这个))
    :source (s45g / 照片
        :quant 1
        :unit (s45h / 组)
        :ARG1-of (s45i / 发回-01
            :ARG2 (s45j / 卫星
                :mod (s45k / 人造))))
    :aspect performance)

# ::snt 46
# sentence level graph:
(s46a / but-91
    :ARG1 (s46b / and
        :op1 (s46c / exist-91
            :ARG1 (s46d / and
                :op1 (s46e / 机身)
                :op2 (s46f / 机翼)
                :part-of (s46g / 架飞机
                    :mod (s46h / 这)))
            :ARG2 (s46i / 标志
                :mod (s46j / 明显)
                :mod (s46k / 空军
                    :place (s46l / country
                        :name (s46n / name :op1 "美国"))))
            :aspect state)
        :op2 (s46m / 破坏-01
            :ARG0 (s46o / 陨石)
            :ARG1 (s46p / 地方
                :quant (s46q / 有些)
                :part-of (s46r / 飞机))
            :mod (s46s / 已)
            :aspect performance))
    :ARG2 (s46t / 完好-01
        :ARG0 (s46u / 机体)
        :mod (s46v / 依然)
        :aspect state)
    :source (s46w / 照片
        :ARG0-of (s46x / 显示-01)))

# ::snt 47
# sentence level graph:
(s47a / but-91
    :ARG1 (s47b / 消失-01
        :ARG0 (s47c / 飞机
            :mod (s47d / 这架))
        :source (s47e / 月球山)
        :manner (s47f / 神秘)
        :temporal (s47g / date-entity :year 1988 :month 7)
        :aspect performance
        :cause-of (s47h / 令-01
            :ARG1 (s47i / 科学家
                :refer-number plural)
            :ARG2 (s47j / 大惑不解-01
                :ARG0 s47i)
            :aspect performance)))

# ::snt 48
# sentence level graph:
(s48a / 引用-01
    :ARG0 (s48b / company
        :name (s48n / name :op1 "环球网"))
    :ARG1 (s48c / 报导-01
        :ARG1 (s48d / have-reason-91
            :ARG1 (s48e / 拒绝-01
                :ARG0 (s48f / individual-person
                    :name (s48n2 / name :op1 "约瑟夫" :op2 "·" :op3 "肯尼迪")
                    :ARG1-of (s48g / have-org-role-91
                        :ARG2 (s48h / country
                            :name (s48n3 / name :op1 "英国"))
                        :ARG3 (s48i / 大使)))
                :ARG1 (s48j / 派发-01
                    :ARG0 s48f
                    :ARG1 (s48k / 签证)
                    :ARG2 (s48l / 人
                        :quant 500
                        :unit (s48m / 名)
                        :mod (s48o / ethnic-group
                            :name (s48n4 / name :op1 "犹太"))
                        :ARG1-of (s48p / 送-01
                            :ARG2 (s48q / 集中营
                                :mod (s48r / 死亡)
                                :mod (s48s / 纳粹)))))
                :temporal (s48t / 时
                    :op1 (s48u / 曾任-01
                        :ARG0 s48f
                        :temporal (s48v / date-entity :century 20 :decade 30)))
                :mod (s48w / 曾)
                :quote s48a
                :aspect performance)
            :ARG2 (s48x / 遭到-01
                :ARG0 s48f
                :ARG1 (s48y / 诅咒
                    :possessor (s48z / 人
                        :mod (s48k2 / ethnic-group
                            :name (s48n5 / name :op1 "犹太"))))
                :quote s48a
                :aspect performance)))
    :aspect performance)

# ::snt 49
# sentence level graph:
(s49a / 引用-01
    :ARG0 (s49b / and
        :op1 (s49c / newspaper
            :name (s49n / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
        :op2 (s49d / newspaper
            :name (s49n2 / name :op1 "《" :op2 "自由" :op3 "时报" :op4 "》")))
    :ARG1 (s49e / 报导-01
        :ARG0 (s49f / newspaper
            :name (s49n3 / name :op1 "美国" :op2 "世界" :op3 "新闻" :op4 "周报"))
        :ARG1 (s49g / 下令-01
            :ARG0 (s49h / individual-person
                :name (s49n4 / name :op1 "宾拉登")
                :ARG1-of (s49i / identity-91
                    :ARG2 (s49j / 首脑
                        :mod (s49k / 恐怖))))
            :ARG1 (s49l / 美女
                :quant 8000
                :unit (s49m / 名)
                :ARG0-of (s49o / 身染-01
                    :ARG1 (s49p / 艾滋))
                :ARG0-of (s49q / 勾引-01
                    :ARG1 (s49r / 大兵
                        :mod (s49s / country
                            :name (s49n5 / name :op1 "美国")))
                    :place (s49t / and
                        :op1 (s49u / 夜总会)
                        :op2 (s49v / 酒吧))
                    :manner (s49w / 专门)
                    :purpose (s49x / and
                        :op1 (s49y / 传播-01
                            :ARG1 (s49z / 绝症
                                :mod (s49k2 / 世纪))
                            :ARG2 s49r)
                        :op2 (s49l2 / 削弱-01
                            :ARG1 (s49m2 / 战力
                                :possessor (s49o2 / 军
                                    :mod (s49p2 / country
                                        :name (s49n6 / name :op1 "美国"))))))))
            :quote s49e
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 50
# sentence level graph:
(s50a / 引用-01
    :ARG0 (s50b / newspaper
        :name (s50n / name :op1 "《" :op2 "时代" :op3 "商报" :op4 "》"))
    :ARG1 (s50c / 报导-01
        :ARG1 (s50d / and
            :op1 (s50e / have-reason-91
                :ARG1 (s50f / 卖-01
                    :ARG0 (s50g / individual-person
                        :name (s50n2 / name :op1 "布什")
                        :ARG1-of (s50h / identity-91
                            :ARG2 (s50i / 总统
                                :place (s50j / country
                                    :name (s50n3 / name :op1 "美国")))))
                    :ARG1 (s50k / island
                        :name (s50n4 / name :op1 "夏威夷"))
                    :ARG2 (s50l / country
                        :name (s50n5 / name :op1 "日本"))
                    :purpose (s50m / 还债-01
                        :ARG0 s50g)
                    :quote s50a)
                :ARG2 (s50o / 庞大-01
                    :ARG0 (s50p / 数字
                        :mod (s50q / 国债))
                    :quote s50a))
            :op2 (s50r / 置于-01
                :ARG1 (s50s / 新闻)
                :ARG2 (s50t / 头版
                    :part-of (s50u / 报
                        :mod (s50v / 该)))
                :mod (s50w / 并))
            :op3 (s50x / 跟进-01
                :ARG0 (s50y / 媒体
                    :quant (s50z / 许多)
                    :mod (s50k2 / 网络))
                :ARG1 (s50l2 / 报导-01)
                :mod (s50m2 / 也))))
    :aspect performance)

# ::snt 51
# sentence level graph:
(s51a / 引用-01
    :ARG0 (s51b / and
        :op1 (s51c / company
            :name (s51n / name :op1 "新华网"))
        :op2 (s51d / newspaper
            :name (s51n2 / name :op1 "《" :op2 "东森" :op3 "新闻" :op4 "报" :op5 "》"))
        :op3 (s51e / 网站
            :possessor (s51f / company
                :name (s51n3 / name :op1 "中央" :op2 "电视台")))
        :op4 (s51g / 等))
    :ARG1 (s51h / 报导-01
        :ARG1 (s51i / 形容-01
            :ARG0 s51b
            :ARG1 (s51j / have-reason-91
                :ARG1 (s51k / 开除-01
                    :ARG0 (s51l / 官员
                        :mod (s51m / 安全)
                        :part-of (s51o / building
                            :name (s51n4 / name :op1 "美国" :op2 "白宫")))
                    :ARG1 (s51p / 实习生
                        :quant 1
                        :mod (s51q / 年轻)
                        :mod (s51r / 女))
                    :quote s51i)
                :ARG2 (s51s / and
                    :op1 (s51t / 引诱-01
                        :ARG0 (s51u / person :refer-person 3rd :refer-number singular)
                        :ARG1 (s51v / individual-person
                            :name (s51n5 / name :op1 "布什" :op2 "总统"))
                        :manner (s51w / 进入-01
                            :ARG0 s51u
                            :ARG1 s51o)
                        :quote s51i)
                    :op2 (s51x / 可能-01
                        :ARG0 (s51y / 操作者
                            :place (s51z / 幕后))
                        :ARG1 (s51k2 / political-party
                            :name (s51n6 / name :op1 "美国" :op2 "民主党"))
                        :quote s51i))))
        :aspect performance)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :before s1b)
               (document-creation-time :before s3a)
               (document-creation-time :overlap s4b)
               (document-creation-time :before s6a)
               (s6a :after s7c)
               (s7c :before s7j)
               (s7c :after s7d)
               (s7d :after s9a)
               (s9a :after s10b)
               (s10b :after s11b)
               (document-creation-time :before s15b)
               (s15b :overlap s15d)
               (document-creation-time :before s16b)
               (document-creation-time :before s18a)
               (document-creation-time :before s19a)
               (document-creation-time :before s20a)
               (document-creation-time :before s21a)
               (document-creation-time :overlap s22l)
               (document-creation-time :before s25a)
               (document-creation-time :before s26a)
               (document-creation-time :before s27a)
               (s27a :after s28b)
               (document-creation-time :before s31a)
               (document-creation-time :before s32b)
               (document-creation-time :before s33a)
               (document-creation-time :before s34a)
               (s34a :after s35c)
               (document-creation-time :before s36a)
               (document-creation-time :before s37a)
               (document-creation-time :before s40a)
               (document-creation-time :before s41a)
               (document-creation-time :before s42b)
               (document-creation-time :before s43a)
               (document-creation-time :before s44a)
               (document-creation-time :before s47b)
               (document-creation-time :before s48a)
               (document-creation-time :before s49a)
               (document-creation-time :before s50a)
               (document-creation-time :before s51a))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1b)
            (author :full-affirmative s1f)
            (author :full-affirmative s2a)
            (author :full-affirmative s3a)
            (author :full-affirmative s4b)
            (author :full-affirmative s4e)
            (author :full-affirmative s5b)
            (author :full-affirmative s6a)
            (author :full-affirmative s7c)
            (author :full-affirmative s7d)
            (author :full-affirmative s7j)
            (author :full-affirmative s8a)
            (author :full-affirmative s9a)
            (author :full-affirmative s10b)
            (author :full-affirmative s11b)
            (author :full-affirmative s11e)
            (author :full-affirmative s12b)
            (s12b :full-affirmative s12c)
            (author :full-affirmative s12g)
            (author :full-affirmative s13b)
            (author :full-affirmative s13q)
            (author :full-affirmative s14a)
            (author :full-affirmative s15b)
            (author :full-affirmative s15d)
            (author :full-affirmative s16b)
            (author :full-affirmative s16k)
            (author :full-affirmative s16u)
            (author :full-affirmative s17b)
            (author :full-affirmative s17e)
            (author :full-affirmative s18a)
            (author :full-affirmative s19a)
            (author :full-affirmative s20a)
            (author :full-affirmative s21a)
            (s21a :full-affirmative s21r)
            (author :full-affirmative s22b)
            (author :full-affirmative s22l)
            (author :full-affirmative s23a)
            (author :full-affirmative s24b)
            (author :full-affirmative s24d)
            (author :full-affirmative s25a)
            (author :full-affirmative s26a)
            (author :full-negative s27a)
            (author :full-affirmative s28b)
            (author :full-affirmative s29b)
            (author :full-affirmative s30a)
            (author :full-affirmative s31a)
            (s31a :partial-affirmative s31e)
            (s31a :partial-affirmative s31m)
            (author :full-affirmative s32b)
            (author :full-affirmative s32p)
            (author :full-affirmative s32r)
            (author :full-affirmative s33a)
            (author :full-affirmative s34a)
            (s34a :partial-affirmative s34d)
            (author :full-affirmative s35a)
            (s35a :partial-affirmative s35c)
            (author :full-affirmative s36a)
            (s36a :partial-affirmative s36e)
            (author :full-affirmative s37a)
            (author :full-affirmative s38a)
            (author :full-affirmative s39a)
            (author :full-affirmative s40a)
            (s40a :partial-affirmative s40e)
            (author :full-affirmative s41a)
            (author :full-affirmative s42b)
            (s42b :partial-affirmative s42h)
            (author :full-affirmative s43a)
            (s43a :partial-affirmative s43m)
            (s43a :partial-affirmative s43v)
            (author :full-affirmative s44a)
            (s44a :partial-affirmative s44d)
            (author :full-affirmative s45a)
            (author :full-affirmative s46c)
            (author :full-affirmative s46m)
            (author :full-affirmative s46t)
            (author :full-affirmative s47b)
            (author :full-affirmative s48a)
            (s48a :partial-affirmative s48e)
            (author :full-affirmative s49a)
            (s49a :partial-affirmative s49g)
            (author :full-affirmative s50a)
            (s50a :partial-affirmative s50f)
            (author :full-affirmative s51a)
            (s51a :partial-affirmative s51k))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4n)
            (s4n :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7t)
            (s7t :same-entity s8r)
            (s8r :same-entity s9n)
            (s9n :same-entity s10q)
            (s10q :same-entity s11r)
            (s11r :same-entity s12p)
            (s12p :same-entity s16p)
            (s16p :same-entity s20w)
            (s20w :same-entity s22m)
            (s22m :same-entity s27p)
            (s27p :same-entity s29d)
            (s29d :same-entity s33c)
            (s34e :same-entity s35d)
            (s35e :same-entity s34f)
            (s37b :same-entity s40b)
            (s42o :same-entity s43s)
            (s42i :same-entity s43w)
            (s44w :same-entity s46r)))

### The annotator's annotation, run 2

# ::snt 1
# sentence level graph:
(s1a / and
    :op1 (s1i / identity-91
        :ARG1 (s1p / newspaper
            :name (s1n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
        :ARG2 (s1x / 小报
            :quant 1
            :unit (s1u / 份)
            :mod (s1m / 超市)
            :place (s1c / country
                :name (s1n2 / name :op1 "美国"))
            :ARG0-of (s1s / 停止-01
                :ARG1 (s1f / 发行-01
                    :ARG1 s1p
                    :aspect process)
                :mod (s1y / 已经)
                :aspect performance))
        :aspect state)
    :op2 (s1w / 闻名-01
        :ARG0 s1p
        :manner (s1b / 报导-01
            :ARG0 s1p
            :ARG1 (s1e / and
                :op1 (s1t1 / 轶事
                    :mod (s1m2 / 奇闻))
                :op2 (s1t2 / 传奇
                    :mod (s1m3 / 都会))
                :op3 (s1t3 / 新闻
                    :mod (s1m4 / 恶搞)))
            :aspect habitual)
        :aspect state))

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2s / 综合-01
        :ARG0 (s2p / 周报
            :mod (s2m / 该))
        :ARG1 (s2e / and
            :op1 (s2n / 新闻
                :ARG0-of (s2q / 奇怪-01
                    :aspect state)
                :mod (s2v / 各式各样))
            :op2 (s2z / 专栏))
        :aspect performance)
    :op2 (s2j / 经-01
        :polarity -
        :ARG0 (s2c / 内容
            :quant (s2k / 许多)
            :part-of s2e)
        :ARG1 (s2r / 程序
            :mod (s2o / 一般)
            :topic (s2n2 / 新闻
                :ARG0-of (s2x / 查证-01
                    :aspect process)))
        :mod (s2d / 都)
        :aspect state))

# ::snt 3
# sentence level graph:
(s3h / 拥有-01
    :ARG0 (s3p / 周报
        :mod (s3m / 该))
    :ARG1 (s3t / 节目
        :quant 1
        :unit (s3u / 个)
        :mod (s3e / 电视)
        :possessor s3p)
    :mod (s3a / 也)
    :temporal (s3c / 曾经)
    :manner (s3d / 短暂)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4s / 停刊-01
        :ARG0 (s4z / 纸本
            :part-of (s4p / newspaper
                :name (s4n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
        :mod (s4y / 已经)
        :temporal (s4m / 目前)
        :aspect state)
    :ARG2 (s4c / 继续-01
        :ARG1 (s4f / 发行-01
            :ARG1 (s4w / 网络版
                :part-of s4p)
            :aspect process)
        :mod (s4r / 仍)
        :aspect process))

# ::snt 5
# sentence level graph:
(s5r / have-reason-91
    :ARG1 (s5c / 称为-01
        :ARG1 (s5p / 周报
            :mod (s5m / 该))
        :ARG2 (s5b / 报纸
            :ARG1-of (s5d / have-degree-91
                :ARG2 (s5i / 创意)
                :ARG3 (s5t / 最))
            :place (s5u / 上
                :op1 (s5h / 历史
                    :mod (s5k / country
                        :name (s5n / name :op1 "美国")))))
        :aspect state)
    :ARG2 (s5n2 / 内容
        :possessor (s5q / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG0-of (s5j / 荒诞不经-01
            :aspect state)))

# ::snt 6
# sentence level graph:
(s6c / 创刊-01
    :ARG0 (s6p / newspaper
        :name (s6n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :temporal (s6d / date-entity
        :year 1979)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7r / have-reason-91
    :ARG1 (s7a / and
        :op1 (s7c / 创立-01
            :ARG0 (s7p / individual-person
                :name (s7n / name :op1 "格内洛索" :op2 "·" :op3 "波普")
                :ARG1-of (s7i / identity-91
                    :ARG2 (s7h / 人
                        :ARG0-of (s7k / 创始-00
                            :aspect performance))))
            :ARG1 (s7w / newspaper
                :name (s7n2 / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")
                :mod (s7b / 版面
                    :mod (s7h2 / 黑白)))
            :purpose (s7y / 运用-01
                :ARG0 s7p
                :ARG1 (s7j / 印刷机
                    :mod (s7h3 / 黑白)
                    :ARG1-of (s7l / 遗留-01
                        :aspect performance))
                :manner (s7f / 充分)
                :aspect process)
            :temporal (s7u / 于是)
            :aspect performance)
        :op2 (s7q / 容纳-01
            :ARG0 s7w
            :ARG1 (s7z / 文章
                :mod (s7m / 那些)
                :ARG0-of (s7v / 符合-01
                    :polarity -
                    :ARG1 (s7d / 标准
                        :possessor (s7g / newspaper
                            :name (s7n3 / name :op1 "《" :op2 "国家" :op3 "询问" :op4 "报" :op5 "》")))
                    :aspect state))
            :aspect state))
    :ARG2 (s7e / 改为-01
        :ARG1 s7g
        :ARG2 (s7o / 版面
            :mod (s7x / 彩色))
        :source (s7s / 版面
            :mod (s7t / 黑白))
        :aspect performance))

# ::snt 8
# sentence level graph:
(s8c / 成为-01
    :ARG0 (s8p / 印刷-01
        :mod (s8h / 黑白)
        :aspect process)
    :ARG1 (s8t / 特色
        :possessor (s8k / 刊
            :mod (s8m / 该)))
    :mod (s8a / 也)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9d / 达到-01
    :ARG0 (s9f / 发行量
        :possessor (s9p / newspaper
            :name (s9n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
    :ARG1 (s9q / 份
        :quant 1200000)
    :temporal (s9y / date-entity
        :era 1980)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10b / but-91
    :ARG1 (s10d / 跌-01
        :ARG0 (s10f / 发行量
            :possessor (s10k / 刊
                :mod (s10m / 该)))
        :ARG1 (s10q / 份
            :quant 83000)
        :temporal (s10t / 至
            :op1 (s10y / date-entity
                :year 2007))
        :mod (s10a / 已经)
        :aspect performance))

# ::snt 11
# sentence level graph:
(s11b / but-91
    :ARG1 (s11s / 停止-01
        :ARG0 (s11c / 公司
            :mod (s11m / 母)
            :ARG1-of (s11i / identity-91
                :ARG2 (s11k / company
                    :name (s11n / name :op1 "美国" :op2 "媒体" :op3 "公司"))))
        :ARG1 (s11f / 发行-01
            :ARG1 (s11p / newspaper
                :name (s11n2 / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
        :temporal (s11d / date-entity
            :year 2007
            :month 7)
        :aspect performance)
    :ARG2 (s11g / 继续-01
        :ARG1 (s11e / 生存-01
            :ARG0 (s11w / 网络版
                :part-of (s11z / 周报))
            :aspect process)
        :mod (s11r / 仍)
        :aspect process))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12a / and
        :op1 (s12c / 宣称-01
            :ARG0 (s12p / person
                :refer-person 3rd
                :refer-number plural)
            :ARG1 (s12t / 真实-01
                :ARG0 (s12r / 报导
                    :possessor s12p
                    :mod (s12d / 都))
                :quote s12c
                :aspect state)
            :aspect performance)
        :op2 (s12i / identity-91
            :ARG1 (s12s / 标语
                :possessor s12p)
            :ARG2 (s12e / 报导-01
                :ARG0 s12p
                :ARG1 (s12f / 事实)
                :mod (s12o / 只)
                :aspect habitual)
            :aspect state))
    :ARG2 (s12w / 为-02
        :ARG0 (s12g / 报导
            :quant (s12q / 大部分))
        :ARG1 (s12m / 目的)
        :purpose (s12h / 博君一笑)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13x / exist-91
        :ARG1 (s13t / 题材
            :ARG1-of (s13r / 报导-01
                :ARG0 (s13p / person
                    :refer-person 3rd
                    :refer-number plural)
                :frequency (s13f / 经常)
                :aspect habitual))
        :ARG2 (s13l / and
            :op1 (s13e / 外星人)
            :op2 (s13h / 航天员
                :mod (s13g / 古代))
            :op3 (s13i / 旅行
                :mod (s13j / 时间))
            :op4 (s13k / 大脚)
            :op5 (s13o / 欧帕兹)
            :op6 (s13d / 等))
        :aspect state)
    :op2 (s13c / 创造-01
        :ARG0 s13p
        :ARG1 (s13w / 人物
            :mod (s13v / 虚拟)
            :ARG0-of (s13u / 出现-01
                :place (s13z / 中
                    :op1 (s13n / 新闻
                        :possessor s13p))
                :frequency (s13y / 重复)
                :aspect habitual)
            :example (s13m / and
                :op1 (s13b / individual-person
                    :name (s13n2 / name :op1 "蝙蝠" :op2 "男孩"))
                :op2 (s13q / 外星人
                    :ARG1-of (s13i2 / identity-91
                        :ARG2 (s13q2 / individual-person
                            :name (s13n3 / name :op1 "P" :op2 "'" :op3 "Lod"))))
                :op3 (s13d2 / 等)))
        :mod (s13s / 甚至)
        :aspect performance))

# ::snt 14
# sentence level graph:
(s14i / identity-91
    :ARG1 (s14d / 大宗
        :ARG1-of (s14h / have-degree-91
            :ARG2 (s14b / 大)
            :ARG3 (s14t / 最))
        :part-of (s14q / 其中))
    :ARG2 (s14a / 活动-01
        :ARG0 (s14e / 外星人)
        :place (s14p / 地球)
        :aspect activity)
    :aspect state)

# ::snt 15
# sentence level graph:
(s15z / and
    :op1 (s15c / 指-01
        :ARG1 (s15x / exist-91
            :ARG1 (s15p / individual-person
                :name (s15n / name :op1 "希拉里" :op2 "·" :op3 "克林顿")
                :ARG1-of (s15i / identity-91
                    :ARG2 (s15f / 第一夫人
                        :mod (s15q / 前)
                        :place (s15k / country
                            :name (s15n2 / name :op1 "美国")))))
            :ARG2 (s15g / 关系
                :mod (s15m / 暧昧)
                :companion (s15e / 外星人
                    :ARG1-of (s15i2 / identity-91
                        :ARG2 (s15l / individual-person
                            :name (s15n3 / name :op1 "P" :op2 "'" :op3 "Lod"))))))
            :quote s15c
            :aspect state)
        :aspect performance)
    :op2 (s15y / 领养-00
        :ARG0 s15p
        :ARG1 (s15b / 宝宝
            :mod (s15w / 外星))
        :temporal (s15h / 后来)
        :mod (s15a / 还)
        :quote s15c
        :aspect performance))

# ::snt 16
# sentence level graph:
(s16a / consecutive
    :op1 (s16b / 报导-01
        :ARG0 (s16k / 刊
            :mod (s16m / 该))
        :ARG1 (s16s / 支持-01
            :ARG0 (s16e / 外星人)
            :ARG1 (s16p / individual-person
                :name (s16n / name :op1 "布什")
                :ARG0-of (s16d / 当-01
                    :ARG1 (s16z / 总统)))
            :quote s16b
            :aspect state)
        :temporal (s16t / 时
            :op1 (s16x / 总统大选
                :temporal (s16y / date-entity
                    :year 2000)))
        :aspect performance)
    :op2 (s16c / 注销-01
        :ARG0 s16k
        :ARG1 (s16h / 照片
            :mod (s16g / 合成)
            :topic (s16w / 握手
                :ARG0 (s16u / 双方)))
        :mod (s16a2 / 还)
        :aspect performance)
    :op3 (s16r / 指-01
        :ARG0 s16k
        :ARG1 (s16v / 当选-01
            :ARG0 (s16q / individual-person
                :name (s16n2 / name :op1 "柯林顿"))
            :reason (s16o / 背书-01
                :ARG0 s16e
                :aspect performance)
            :temporal (s16j / date-entity
                :year 1992)
            :mod (s16f / 也)
            :quote s16r
            :aspect performance)
        :mod (s16l / 甚至)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17h / 荒唐-01
        :ARG0 (s17c / 内容
            :possessor (s17p / 周报))
        :aspect state)
    :ARG2 (s17y / 拥有-01
        :ARG0 (s17e / 编辑
            :ARG3-of (s17o / have-org-role-91
                :ARG2 s17p))
        :ARG1 (s17n / 能力
            :purpose (s17d / 点出-01
                :ARG0 s17e
                :ARG1 (s17a / and
                    :op1 (s17r / 荒谬
                        :part-of (s17x / 新闻
                            :ARG0-of (s17z / 真实-01
                                :aspect state)))
                    :op2 (s17k / 可笑))
                :place (s17t / 标题)
                :aspect performance))
        :mod (s17m / 也)
        :aspect state))

# ::snt 18
# sentence level graph:
(s18c / 刊登-01
    :ARG0 (s18p / thing
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s18w / 位置
        :ARG0-of (s18x / 显著-01
            :aspect state))
    :ARG2 (s18a / 篇
        :quant 1
        :topic (s18f / 复制-01
            :ARG0 (s18s / country
                :name (s18n / name :op1 "苏联"))
            :ARG1 (s18h / individual-person
                :name (s18n2 / name :op1 "希特勒")
                :quant 10000
                :unit (s18u / 个))
            :aspect performance))
    :temporal (s18t / 时
        :op1 (s18z / 争论-01
            :ARG0 (s18q / 全世界)
            :ARG1 (s18m / 问题
                :mod (s18d / 道德)
                :topic (s18r / 复制人))
            :aspect process))
    :aspect performance)

# ::snt 19
# sentence level graph:
(s19b / 报导-01
    :ARG0 (s19p / person
        :refer-person 3rd
        :refer-number plural)
    :ARG1 (s19a / 篇
        :quant 1
        :topic (s19m / 买通-01
            :ARG0 (s19c / country
                :name (s19n / name :op1 "美国"))
            :ARG1 (s19e / 外星人)
            :purpose (s19z / 追杀-01
                :ARG0 s19e
                :ARG1 (s19y / individual-person
                    :name (s19n2 / name :op1 "宾拉登"))
                :aspect process)
            :aspect performance))
    :purpose (s19s / 讽刺-01
        :ARG1 (s19g / 政策
            :mod (s19w / 外交)
            :possessor s19c)
        :aspect process)
    :mod (s19x / 也)
    :aspect performance)

# ::snt 20
# sentence level graph:
(s20t / 贴到-01
    :ARG0 (s20z / 者
        :ARG0-of (s20h / 好事-01
            :aspect habitual))
    :ARG1 (s20w / 墙
        :possessor (s20j / 记者团
            :part-of (s20o / government-organization
                :name (s20n / name :op1 "美国" :op2 "参议院"))))
    :ARG2 (s20x / 新闻
        :quant 1
        :unit (s20u / 篇)
        :possessor (s20k / 刊
            :mod (s20m / 该))
        :topic (s20i / identity-91
            :ARG1 (s20s / 参议员
                :quant 12
                :unit (s20q / 位)
                :place (s20c / country
                    :name (s20n2 / name :op1 "美国")))
            :ARG2 (s20e / 外星人)))
    :mod (s20g / 甚至)
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21p / 批评-01
    :ARG0 (s21j / 记者
        :quant (s21q / 某些))
    :ARG1 (s21s / 少算-01
        :ARG0 s21j
        :ARG1 (s21e / 外星人
            :quant (s21v / value-interval :op1 3 :op2 4)
            :unit (s21u / 个)
            :place (s21z / 中
                :op1 (s21c / 参议院)))
        :mod (s21m / 至少)
        :quote s21p
        :aspect performance)
    :manner (s21k / 开玩笑)
    :aspect performance)

# ::snt 22
# sentence level graph:
(s22j / 坚持-01
    :ARG0 (s22p / newspaper
        :name (s22n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :ARG1 (s22b / 报导-01
        :ARG0 s22p
        :ARG1 (s22e / 事件
            :mod (s22m / 这些)
            :mod (s22x / 新闻)
            :mod (s22g / 怪异)
            :ARG1-of (s22h / 忽略-01
                :ARG0 (s22d / 媒体
                    :mod (s22z / 主流))
                :aspect performance))
        :aspect habitual)
    :mod (s22o / 只有)
    :mod (s22r / 仍)
    :temporal (s22t / 同时
        :op1 (s22c / 转向-01
            :ARG0 (s22x2 / 小报
                :mod (s22q / 八卦)
                :mod (s22w / 其他))
            :ARG1 (s22y / 报导-01
                :ARG0 s22x2
                :ARG1 (s22a / and
                    :op1 (s22i / 隐私
                        :mod (s22k / 名人))
                    :op2 (s22l / 八卦))
                :aspect habitual)
            :manner (s22f / 纷纷)
            :aspect process))
    :aspect process)

# ::snt 23
# sentence level graph:
(s23s / 言-01
    :ARG0 (s23p / individual-person
        :name (s23n / name :op1 "马克" :op2 "·" :op3 "米勒")
        :ARG1-of (s23i / identity-91
            :ARG2 (s23z / 者
                :ARG0-of (s23w / 写-01
                    :ARG1 (s23x / 新闻
                        :quant (s23q / 数百)
                        :unit (s23u / 篇)
                        :possessor (s23k / 刊
                            :mod (s23m / 该)))
                    :aspect performance))))
    :ARG1 (s23v / 虚构-01
        :ARG1 (s23e / 新闻
            :mod (s23t / 这些)
            :quant (s23c / percentage-entity :value 100))
        :quote s23s
        :aspect state)
    :aspect performance)

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24h / 荒诞不经-01
        :ARG0 (s24c / 内容)
        :aspect state)
    :ARG2 (s24a / and
        :op1 (s24x / 遵循-01
            :ARG0 (s24n / 内容
                :mod (s24m / 新闻)
                :possessor (s24p / newspaper
                    :name (s24n2 / name :op1 "世界" :op2 "新闻" :op3 "周报")))
            :ARG1 (s24g / 格式
                :mod (s24r / 新闻)
                :mod (s24o / 报导))
            :manner (s24y / 严格)
            :mod (s24z / 仍然)
            :aspect state)
        :op2 (s24e / exist-91
            :ARG1 s24n
            :ARG2 (s24l / and
                :op1 (s24d / 日期
                    :mod (s24q / 报导))
                :op2 (s24s / 来源
                    :mod (s24t / 新闻))
                :op3 (s24f / 说法
                    :mod (s24k / 专家))
                :op4 (s24w / 等等))
            :aspect state)))

# ::snt 25
# sentence level graph:
(s25g / 告诉-01
    :ARG0 (s25e / 编辑
        :ARG3-of (s25o / have-org-role-91
            :ARG2 (s25k / 刊
                :mod (s25m / 该))))
    :ARG2 (s25p / individual-person
        :name (s25n / name :op1 "米勒"))
    :ARG1 (s25r / have-reason-91
        :ARG1 (s25b / 看起来-01
            :ARG0 (s25x / 新闻
                :ARG1-of (s25w / 写-01
                    :ARG0 (s25h / person
                        :refer-person 3rd
                        :refer-number singular)
                    :aspect performance))
            :ARG1 (s25y / 有-01
                :ARG1 (s25z / 一回事))
            :manner (s25f / 表面)
            :quote s25g
            :aspect state)
        :ARG2 (s25m2 / 满足-01
            :ARG0 (s25t / person
                :refer-person 3rd
                :refer-number plural)
            :ARG1 (s25a / and
                :op1 (s25d / 读者
                    :quant (s25q / 一半)
                    :ARG0-of (s25c / 认真-01
                        :aspect state))
                :op2 (s25i / 读者
                    :quant (s25j / 一半)
                    :ARG0-of (s25l / 当-01
                        :ARG1 (s25u / 新闻)
                        :ARG2 (s25v / 笑话)
                        :aspect process)))
            :temporal (s25s / 同时)
            :quote s25g
            :aspect process))
    :aspect performance)

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26r / 回忆-01
        :ARG0 (s26e / 编辑
            :quant 1
            :unit (s26u / 位))
        :ARG1 (s26x / 新闻
            :quant 1
            :unit (s26q / 个)
            :ARG1-of (s26w / 写-01
                :ARG0 s26e
                :aspect performance)
            :topic (s26c / consecutive
                :op1 (s26d / 节食-01
                    :ARG0 (s26m / 一个人)
                    :extent (s26t / 饿
                        :degree intensifier)
                    :quote s26r
                    :aspect process)
                :op2 (s26f / 追-01
                    :ARG0 s26m
                    :ARG1 (s26z / 侏儒)
                    :instrument (s26y / 斧头)
                    :reason (s26g / 看成-01
                        :ARG0 s26m
                        :ARG1 s26z
                        :ARG2 (s26j / 鸡)
                        :aspect performance)
                    :quote s26r
                    :aspect process)))
        :temporal (s26s / 时
            :op1 (s26v / 受访-01
                :ARG0 s26e
                :aspect process))
        :temporal (s26k / 曾)
        :aspect performance)
    :op2 (s26b / but-91
        :ARG1 (s26h / 虚构-01
            :ARG1 s26x
            :extent (s26n / 完全)
            :aspect state)
        :ARG2 (s26i / 写成-01
            :ARG1 s26x
            :ARG2 (s26o / 有-01
                :ARG1 (s26p / 那么回事)
                :mod (s26l / 似乎)
                :aspect state)
            :aspect performance)))

# ::snt 27
# sentence level graph:
(s27h / 怀疑-01
    :polarity -
    :ARG0 (s27p / newspaper
        :name (s27n / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》"))
    :ARG1 (s27z / 真实-01
        :ARG0 (s27b / 报导-01
            :ARG0 s27p
            :aspect performance)
        :aspect state)
    :manner (s27g / 公开)
    :frequency (s27c / 从)
    :temporal (s27t / 以前
        :op1 (s27d / date-entity
            :year 2004))
    :aspect habitual)

# ::snt 28
# sentence level graph:
(s28b / but-91
    :ARG1 (s28k / 开始-01
        :ARG0 (s28p / 刊
            :mod (s28m / 该))
        :ARG1 (s28j / 加注-00
            :ARG0 s28p
            :ARG1 (s28w / 警语
                :topic (s28d / 抛开-01
                    :ARG0 (s28r / 者
                        :ARG0-of (s28u / 读-01
                            :aspect habitual))
                    :ARG1 (s28x / 不信任
                        :possessor s28r)
                    :purpose (s28y / 娱乐-01
                        :aspect process)
                    :temporal (s28z / 暂时)
                    :aspect performance))
            :aspect performance)
        :temporal (s28t / date-entity
            :year 2004)
        :aspect performance))

# ::snt 29
# sentence level graph:
(s29r / have-reason-91
    :ARG1 (s29d / 导致-01
        :ARG0 (s29e / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s29a / and
            :op1 (s29y / 引用-01
                :ARG0 (s29m / 媒体
                    :mod (s29z / 中文)
                    :ARG0-of (s29u / 不明就里-01
                        :aspect state))
                :ARG1 (s29b / 报导)
                :aspect performance)
            :op2 (s29c / 成为-01
                :ARG0 s29b
                :ARG1 (s29t / 谣言
                    :mod (s29w / 网络)
                    :example (s29j / 报导
                        :mod (s29k / 假)
                        :topic (s29f / 飞碟
                            :mod (s29g / 外星人))))
                :mod (s29x / 特别)
                :aspect performance))
        :frequency (s29q / 有时)
        :aspect performance)
    :ARG2 (s29h / 看起来-01
        :ARG0 (s29n / 新闻
            :possessor (s29p / newspaper
                :name (s29n2 / name :op1 "《" :op2 "世界" :op3 "新闻" :op4 "周报" :op5 "》")))
        :ARG1 (s29i / 有-01
            :ARG1 (s29o / 一回事))
        :aspect state))

# ::snt 30
# sentence level graph:
(s30i / identity-91
    :ARG1 (s30z / thing
        :ARG1-of (s30h / have-degree-91
            :ARG2 (s30w / 著名-01
                :aspect state)
            :ARG3 (s30t / 最))
        :part-of (s30q / 其中))
    :ARG2 (s30n / 新闻
        :topic (s30h2 / 怀孕-01
            :ARG0 (s30m / 木乃伊)
            :aspect state))
    :aspect state)

# ::snt 31
# sentence level graph:
(s31b / 表示-01
    :ARG0 (s31n / 新闻
        :mod (s31m / 该))
    :ARG1 (s31a / and
        :op1 (s31x / 响应-01
            :ARG0 (s31p / 木乃伊
                :quant 1
                :unit (s31u / 个)
                :ARG1-of (s31c / 出土-01
                    :aspect performance))
            :ARG1 (s31h / 呼唤-01
                :ARG0 (s31k / 看守人
                    :mod (s31g / 博物馆))
                :ARG1 (s31l / 爱))
            :quote s31b
            :aspect performance)
        :op2 (s31y / 怀-02
            :ARG0 s31p
            :ARG1 (s31d / 孩子
                :possessor s31k)
            :mod (s31s / 甚至)
            :quote s31b
            :aspect state))
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32l / 历经-01
        :ARG0 (s32n / 新闻
            :mod (s32m / 此))
        :ARG1 (s32e / and
            :op1 (s32b / 报导-01
                :ARG0 (s32w / newspaper
                    :name (s32n2 / name :op1 "《" :op2 "文汇报" :op3 "》")
                    :place (s32x / country-region
                        :name (s32n3 / name :op1 "香港"))))
            :op2 (s32c / 报导-01
                :ARG0 (s32y / 新浪网
                    :place (s32z / country
                        :name (s32n4 / name :op1 "中国"))))
            :op3 (s32t / 转寄-00
                :ARG1 (s32i / 信件
                    :quant (s32q / 大量))))
        :aspect performance)
    :op2 (s32f / 流传-01
        :ARG0 s32n
        :extent (s32g / 广)
        :aspect process)
    :op3 (s32p / 评为-01
        :ARG1 s32n
        :ARG2 (s32h / 新闻
            :mod (s32j / 假)
            :quant 10
            :mod (s32k / 之一)
            :temporal (s32d / date-entity
                :year 2002))
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33y / 引用-01
    :ARG0 (s33p / company
        :name (s33n / name :op1 "凤凰网"))
    :ARG1 (s33x / 新闻
        :mod (s33m / 该))
    :temporal (s33t / 直到
        :op1 (s33d / date-entity
            :year 2012))
    :mod (s33r / 仍)
    :aspect process)

# ::snt 34
# sentence level graph:
(s34y / 引用-01
    :ARG0 (s34p / newspaper
        :name (s34n / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s34b / 报导-01
        :ARG1 (s34t / 拍到-01
            :ARG0 (s34k / government-organization
                :name (s34n2 / name :op1 "NASA"))
            :ARG1 (s34z / 照片
                :quant 1
                :unit (s34u / 张)
                :topic (s34w / 天国
                    :mod (s34v / 宇宙)))
            :temporal (s34d / date-entity
                :year 1993)
            :mod (s34m / 早)
            :mod (s34j / 就)
            :quote s34y
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35s / 摄-01
        :ARG0 (s35k / government-organization
            :name (s35n / name :op1 "NASA"))
        :ARG1 (s35z / 照
            :mod (s35m / 这张)
            :mod (s35c / 城市
                :mod (s35t / 天国))
            :ARG0-of (s35x / 散发-01
                :ARG1 (s35g / 光芒
                    :ARG0-of (s35h / 璀璨-01
                        :aspect state))
                :place (s35i / 中
                    :op1 (s35j / 黑暗))
                :aspect process))
        :medium (s35w / product
            :name (s35n2 / name :op1 "哈伯" :op2 "望远镜"))
        :temporal (s35q / 前
            :op1 (s35u / temporal-quantity
                :quant 16
                :unit (s35v / 年)))
        :mod (s35f / 据传)
        :aspect performance)
    :op2 (s35y / 引起-01
        :ARG0 s35z
        :ARG1 (s35e / 兴趣
            :possessor (s35p / individual-person
                :name (s35n3 / name :op1 "柯林顿")
                :ARG1-of (s35i2 / identity-91
                    :ARG2 (s35r / 总统
                        :mod (s35l / 前)
                        :place (s35o / country
                            :name (s35n4 / name :op1 "美国"))))))
        :aspect performance)
    :op3 (s35d / 请求-01
        :ARG0 (s35b / individual-person
            :name (s35n5 / name :op1 "若望" :op2 "·" :op3 "保禄" :op4 "二世")
            :ARG1-of (s35i3 / identity-91
                :ARG2 (s35h2 / 教宗
                    :mod (s35y2 / 已故))))
        :ARG2 (s35k2 / 看-01
            :ARG0 s35b
            :ARG1 s35z
            :aspect performance)
        :mod (s35a2 / 还)
        :temporal (s35c2 / 曾)
        :aspect performance))

# ::snt 36
# sentence level graph:
(s36y / 引用-01
    :ARG0 (s36p / newspaper
        :name (s36n / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s36b / 报导-01
        :ARG1 (s36a / and
            :op1 (s36g / 公布-01
                :ARG0 (s36r / individual-person
                    :name (s36n2 / name :op1 "克芬德" :op2 "·" :op3 "路丁")
                    :ARG1-of (s36i / identity-91
                        :ARG2 (s36h / 博士))
                    :ARG1-of (s36i2 / identity-91
                        :ARG2 (s36t / 学家
                            :mod (s36u / 天文)
                            :quant 1
                            :unit (s36v / 位)
                            :place (s36c / country
                                :name (s36n3 / name :op1 "美国")))))
                :ARG1 (s36f / 发现
                    :possessor s36r
                    :mod (s36j / 惊人))
                :temporal (s36d / date-entity
                    :year 1995)
                :quote s36y
                :aspect performance)
            :op2 (s36s / 声称-01
                :ARG0 s36r
                :ARG1 (s36k / 看到-01
                    :ARG0 s36r
                    :ARG1 (s36e / 飞行-01
                        :ARG0 (s36w / 轰炸机
                            :quant 4
                            :unit (s36x / 架)
                            :place (s36c2 / country
                                :name (s36n4 / name :op1 "美国"))
                            :ARG0-of (s36m / 失踪-01
                                :temporal (s36q / 时期
                                    :mod (s36z / 二战))
                                :aspect performance))
                        :manner (s36o / 编队)
                        :place (s36l / 空域
                            :mod (s36h2 / 火星))
                        :quote s36s
                        :aspect process)
                    :temporal (s36l2 / 时
                        :op1 (s36g2 / 观察-01
                            :ARG0 s36r
                            :ARG1 (s36h3 / 火星)
                            :aspect process))
                    :manner (s36a2 / 意外)
                    :quote s36s
                    :aspect performance)
                :quote s36y
                :aspect performance)))
    :aspect performance)

# ::snt 37
# sentence level graph:
(s37y / 引用-01
    :ARG0 (s37p / newspaper
        :name (s37n / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s37b / 报导-01
        :ARG1 (s37a / and
            :op1 (s37k / 刊载-01
                :ARG0 s37p
                :ARG1 (s37z / 照片
                    :quant 1
                    :unit (s37u / 张)
                    :place (s37s / 上空
                        :op1 (s37c / city
                            :name (s37n2 / name :op1 "巴格达"))))
                :manner (s37d / 篇幅
                    :mod (s37e / 大))
                :quote s37y
                :aspect performance)
            :op2 (s37h / 酷似-01
                :ARG0 s37z
                :ARG1 (s37l / 脸庞
                    :mod (s37m / 狰狞)
                    :possessor (s37q / 撒旦魔))
                :quote s37y
                :aspect state)))
    :aspect performance)

# ::snt 38
# sentence level graph:
(s38i / identity-91
    :ARG1 (s38b / 标题
        :mod (s38d / 大)
        :possessor (s38w / 文
            :mod (s38m / 该)))
    :ARG2 (s38c / 出现-01
        :ARG0 (s38l / 脸庞
            :possessor (s38s / 撒旦魔))
        :place (s38y / country
            :name (s38n / name :op1 "伊拉克"))
        :aspect performance)
    :aspect state)

# ::snt 39
# sentence level graph:
(s39k / 刊登-01
    :ARG1 (s39j / 右下角
        :part-of (s39w / 文
            :mod (s39m / 该)))
    :ARG2 (s39z / 照片
        :possessor (s39p / individual-person
            :name (s39n / name :op1 "萨达姆")
            :ARG1-of (s39i / identity-91
                :ARG2 (s39t / 总统
                    :mod (s39q / 前)
                    :place (s39c / country
                        :name (s39n2 / name :op1 "伊拉克"))))))
    :manner (s39e / 特意)
    :temporal (s39s / 同时)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40y / 引用-01
    :ARG0 (s40p / newspaper
        :name (s40n / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s40b / 报导-01
        :ARG1 (s40a / and
            :op1 (s40t / 拍到-01
                :ARG0 (s40k / government-organization
                    :name (s40n2 / name :op1 "NASA"))
                :ARG1 (s40z / 云图
                    :quant 1
                    :unit (s40u / 张)
                    :mod (s40w / 卫星)
                    :topic (s40e / 地球)
                    :place-of (s40j / 惊现-01
                        :ARG1 (s40f / 脸孔
                            :mod (s40g / 邪恶)
                            :mod (s40h / 撒旦))
                        :aspect performance))
                :quote s40y
                :aspect performance)
            :op2 (s40c / 覆盖-01
                :ARG0 (s40d / 脸
                    :mod (s40m / 这张))
                :ARG1 (s40q / 地球
                    :quant (s40r / 半颗))
                :extent (s40x / 整整)
                :quote s40y
                :aspect state)
            :op3 (s40v / 吓坏-01
                :ARG0 (s40l / 表情
                    :ARG0-of (s40i / 龇牙裂嘴-01
                        :aspect state))
                :ARG1 (s40o / 人
                    :quant (s40s / 许多))
                :mod (s40ge / 更)
                :quote s40y
                :aspect performance)
            :op4 (s40bt / but-91
                :ARG1 (s40jc / 坚称-01
                    :ARG0 s40k
                    :ARG1 (s40qq / 属-01
                        :ARG0 (s40yq / 一切)
                        :ARG1 (s40hj / 巧合)
                        :extent (s40cl / 纯))
                    :quote s40y
                    :aspect performance)
                :ARG2 (s40rn / 认为-01
                    :ARG0 (s40ex / and
                        :op1 (s40x2 / 专家
                            :quant (s40s2 / 许多))
                        :op2 (s40x3 / 观测员
                            :mod (s40x4 / 独立)))
                    :ARG1 (s40id / identity-91
                        :ARG1 (s40th / thing
                            :refer-person 3rd
                            :refer-number singular)
                        :ARG2 (s40yz / 预兆
                            :mod (s40qa / 强大)
                            :topic (s40lz / 来临-01
                                :ARG0 (s40wd / 末日
                                    :mod (s40wr / 世界))
                                :temporal (s40jz / 即将)
                                :aspect process)))
                    :manner (s40yi / 一致)
                    :quote s40y
                    :aspect performance))))
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41b / but-91
    :ARG1 (s41c / 认为-01
        :ARG0 (s41d / 当局)
        :ARG1 (s41e / 具-01
            :polarity -
            :ARG0 (s41f / 照片)
            :ARG1 (s41g / 意义
                :quant (s41h / 任何))
            :quote s41c
            :aspect state)
        :aspect performance)
    :ARG2 (s41i / 要求-02
        :ARG0 (s41j / individual-person
            :name (s41k / name :op1 "柯林顿")
            :ARG1-of (s41l / identity-91
                :ARG2 (s41m / 总统
                    :mod (s41n / 前)
                    :place (s41o / country
                        :name (s41p / name :op1 "美国")))))
        :ARG1 (s41q / person
            :refer-person 3rd
            :refer-number plural)
        :ARG2 (s41r / 复制-01
            :ARG1 s41f
            :ARG2 (s41s / 人物
                :mod (s41t / 宗教)
                :ARG0-of (s41u / 具-01
                    :ARG1 (s41v / 影响力))
                :example (s41w / and
                    :op1 (s41x / individual-person
                        :name (s41y / name :op1 "葛培理")
                        :ARG1-of (s41z / identity-91
                            :ARG2 (s41aa / 牧师)))
                    :op2 (s41ab / individual-person
                        :name (s41ac / name :op1 "教宗" :op2 "若望" :op3 "保禄" :op4 "二世"))
                    :op3 (s41ad / 等)))
            :aspect performance)
        :mod (s41ae / 仍)
        :aspect performance))

# ::snt 42
# sentence level graph:
(s42a / and
    :op1 (s42y / 引用-01
        :ARG0 (s42w / and
            :op1 (s42p / newspaper
                :name (s42n / name :op1 "《" :op2 "人民报" :op3 "》"))
            :op2 (s42p2 / newspaper
                :name (s42n2 / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
            :op3 (s42p3 / company
                :name (s42n3 / name :op1 "新唐人" :op2 "电视")))
        :ARG1 (s42b / 报导-01
            :ARG1 (s42c / and
                :op1 (s42d / 发现-01
                    :ARG1 (s42e / 芯片
                        :ARG1-of (s42f / 植入-00
                            :ARG0 (s42g / 外星人))
                        :place (s42h / 上
                            :op1 (s42i / 头骨
                                :part-of (s42j / individual-person
                                    :name (s42k / name :op1 "拿破仑")))))
                    :quote s42y
                    :aspect performance)
                :op2 (s42l / 达-01
                    :polarity -
                    :ARG0 (s42m / 现代人)
                    :ARG1 (s42q / 技术
                        :mod (s42r / 制造-01)
                        :possessor (s42s / 芯片
                            :mod (s42t / 该)))
                    :mod (s42u / 还)
                    :quote s42y
                    :aspect state)
                :op3 (s42v / 制造-01
                    :ARG0 (s42x / 外星人
                        :mod (s42z / 只有))
                    :ARG1 s42s
                    :quote s42y
                    :aspect performance)))
        :aspect performance)
    :op2 (s42aa / 引起-01
        :ARG0 (s42ab / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s42ac / 轩然大波)
        :temporal (s42ad / 于是)
        :aspect performance))

# ::snt 43
# sentence level graph:
(s43c / 称-01
    :ARG0 (s43p / individual-person
        :name (s43n / name :op1 "弗拉季米尔" :op2 "．" :op3 "阿扎扎")
        :ARG1-of (s43i / identity-91
            :ARG2 (s43h / 会长
                :ARG3-of (s43o / have-org-role-91
                    :ARG2 (s43x / 学会
                        :mod (s43y / 飞碟学)
                        :mod (s43z / 应用)
                        :place (s43k / country
                            :name (s43n2 / name :op1 "俄罗斯"))))))
        :ARG1-of (s43i2 / identity-91
            :ARG2 (s43u / 院士
                :ARG3-of (s43o2 / have-org-role-91
                    :ARG2 (s43v / 科学院
                        :place s43k)))))
    :ARG2 (s43a / consecutive
        :op1 (s43j / 进行-01
            :ARG0 (s43f / 科学家
                :place (s43g / country
                    :name (s43n3 / name :op1 "法国")))
            :ARG1 (s43l / 检查-01
                :ARG1 (s43m / 遗骸
                    :possessor (s43q / individual-person
                        :name (s43n4 / name :op1 "拿破仑")))
                :manner (s43s / 秘密)
                :aspect performance)
            :temporal (s43t / 曾)
            :quote s43c
            :aspect performance)
        :op2 (s43d / 发现-01
            :ARG0 s43f
            :ARG1 (s43e / 芯片
                :quant 1
                :unit (s43w / 枚)
                :mod (s43r / 神秘)
                :ARG1-of (s43b / 解释-01
                    :polarity -
                    :aspect performance)
                :place (s43aa / 中
                    :op1 (s43ab / 头骨
                        :part-of s43q)))
            :mod (s43ac / 竟)
            :quote s43c
            :aspect performance))
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44y / 引用-01
    :ARG0 (s44p / newspaper
        :name (s44n / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
    :ARG1 (s44b / 报导-01
        :ARG1 (s44g / 公布-01
            :ARG0 (s44s / 科学家
                :mod (s44q / 前)
                :place (s44c / country
                    :name (s44n2 / name :op1 "苏联")))
            :ARG1 (s44x / 消息
                :quant 1
                :unit (s44u / 条)
                :mod (s44j / 惊人)
                :topic (s44t / 停放-01
                    :ARG1 (s44z / 轰炸机
                        :quant 1
                        :unit (s44v / 架)
                        :mod (s44h / 重型)
                        :place (s44k / country
                            :name (s44n3 / name :op1 "美国"))
                        :temporal (s44e / 时期
                            :mod (s44f / 二战)))
                    :ARG2 (s44w / 中
                        :op1 (s44d / 火山口
                            :place (s44m / 一面
                                :ARG0-of (s44r / 背向-01
                                    :ARG1 (s44a / 地球))
                                :part-of (s44l / 月球))))
                    :aspect state))
            :temporal (s44o / date-entity
                :year 1987)
            :quote s44y
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45d / 得知-01
    :ARG0 (s45s / 科学家
        :mod (s45q / 前)
        :place (s45c / country
            :name (s45n / name :op1 "苏联")))
    :ARG1 (s45x / 消息
        :mod (s45m / 这个))
    :ARG2 (s45z / 照片
        :quant 1
        :unit (s45u / 组)
        :ARG1-of (s45f / 发回-01
            :ARG0 (s45w / 卫星
                :mod (s45r / 人造))
            :aspect performance))
    :aspect performance)

# ::snt 46
# sentence level graph:
(s46b / but-91
    :ARG1 (s46a / and
        :op1 (s46e / exist-91
            :ARG1 (s46j / 上
                :op1 (s46k / and
                    :op1 (s46l / 机身
                        :part-of (s46f / 飞机
                            :mod (s46m / 这)))
                    :op2 (s46n / 机翼
                        :part-of s46f)))
            :ARG2 (s46o / 标志
                :mod (s46p / 空军
                    :place (s46q / country
                        :name (s46r / name :op1 "美国")))
                :ARG0-of (s46s / 明显-01
                    :aspect state))
            :source (s46t / 显示-01
                :ARG0 (s46u / 照片)
                :aspect state)
            :aspect state)
        :op2 (s46c / 破坏-01
            :ARG0 (s46d / 陨石)
            :ARG1 (s46g / 地方
                :part-of (s46h / 飞机)
                :quant (s46i / 有些))
            :mod (s46v / 已)
            :aspect performance))
    :ARG2 (s46w / 完好-01
        :ARG0 (s46x / 机体
            :part-of s46h)
        :mod (s46y / 依然)
        :aspect state))

# ::snt 47
# sentence level graph:
(s47b / but-91
    :ARG1 (s47a / and
        :op1 (s47x / 消失-01
            :ARG0 (s47f / 飞机
                :mod (s47t / 这架))
            :source (s47m / 月球山)
            :manner (s47s / 神秘)
            :mod (s47r / 竟然)
            :temporal (s47d / date-entity
                :year 1988
                :month 7)
            :aspect performance)
        :op2 (s47l / 令-01
            :ARG0 s47x
            :ARG1 (s47k / 科学家
                :refer-number plural)
            :ARG2 (s47h / 大惑不解
                :ARG0 s47k)
            :aspect performance)))

# ::snt 48
# sentence level graph:
(s48a / 引用-01
    :ARG0 (s48w / company
        :name (s48n / name :op1 "环球网"))
    :ARG1 (s48b / 报导-01
        :ARG1 (s48c / have-reason-91
            :ARG1 (s48d / 拒绝-01
                :ARG0 (s48p / individual-person
                    :name (s48n2 / name :op1 "约瑟夫" :op2 "·" :op3 "肯尼迪")
                    :ARG0-of (s48e / 曾任-01
                        :ARG1 (s48f / 大使
                            :ARG3-of (s48g / have-org-role-91
                                :ARG2 (s48h / country
                                    :name (s48n3 / name :op1 "英国"))))
                        :temporal (s48i / date-entity
                            :decade 30
                            :century 20)
                        :aspect state))
                :ARG1 (s48j / 派发-01
                    :ARG0 s48p
                    :ARG1 (s48k / 签证)
                    :ARG2 (s48l / 人
                        :quant 500
                        :unit (s48m / 名)
                        :mod (s48o / ethnic-group
                            :name (s48n4 / name :op1 "犹太"))
                        :ARG1-of (s48q / 送-01
                            :ARG2 (s48r / 营
                                :mod (s48s / 集中)
                                :mod (s48t / 死亡)
                                :mod (s48u / ethnic-group
                                    :name (s48n5 / name :op1 "纳粹"))))))
                :temporal (s48v / 曾)
                :quote s48a
                :aspect performance)
            :ARG2 (s48x / 诅咒-01
                :ARG0 (s48y / 人
                    :mod (s48z / ethnic-group
                        :name (s48n6 / name :op1 "犹太")))
                :ARG1 s48p
                :quote s48a
                :aspect performance)))
    :aspect performance)

# ::snt 49
# sentence level graph:
(s49a / 引用-01
    :ARG0 (s49w / and
        :op1 (s49p / newspaper
            :name (s49n / name :op1 "《" :op2 "大纪元" :op3 "时报" :op4 "》"))
        :op2 (s49p2 / newspaper
            :name (s49n2 / name :op1 "《" :op2 "自由" :op3 "时报" :op4 "》")))
    :ARG1 (s49b / 报导-01
        :ARG0 (s49q / newspaper
            :name (s49n3 / name :op1 "美国" :op2 "世界" :op3 "新闻" :op4 "周报"))
        :ARG1 (s49c / 下令-01
            :ARG0 (s49d / individual-person
                :name (s49n4 / name :op1 "宾拉登")
                :ARG1-of (s49i / identity-91
                    :ARG2 (s49h / 首脑
                        :mod (s49m / 恐怖))))
            :ARG1 (s49e / 勾引-01
                :ARG0 (s49f / 美女
                    :quant 8000
                    :unit (s49u / 名)
                    :ARG0-of (s49g / 身染-01
                        :ARG1 (s49j / 艾滋)))
                :ARG1 (s49k / 大兵
                    :mod (s49l / country
                        :name (s49n5 / name :op1 "美国")))
                :place (s49o / and
                    :op1 (s49r / 夜总会)
                    :op2 (s49s / 酒吧))
                :manner (s49t / 专门)
                :purpose (s49v / and
                    :op1 (s49x / 传播-01
                        :ARG0 s49f
                        :ARG1 (s49y / 绝症
                            :mod (s49z / 世纪))
                        :ARG2 s49k
                        :aspect process)
                    :op2 (s49aa / 削弱-01
                        :ARG0 s49f
                        :ARG1 (s49ab / 战力
                            :possessor (s49ac / 美军))
                        :aspect process))
                :quote s49b
                :aspect performance)
            :mod (s49ad / 据传)
            :quote s49b
            :aspect performance)
        :aspect performance)
    :aspect performance)

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50y / 引用-01
        :ARG0 (s50p / newspaper
            :name (s50n / name :op1 "《" :op2 "时代" :op3 "商报" :op4 "》"))
        :ARG1 (s50b / 报导-01
            :ARG1 (s50r / have-reason-91
                :ARG1 (s50m / 卖-01
                    :ARG0 (s50c / individual-person
                        :name (s50n2 / name :op1 "布什")
                        :ARG1-of (s50i / identity-91
                            :ARG2 (s50z / 总统
                                :place (s50k / country
                                    :name (s50n3 / name :op1 "美国")))))
                    :ARG1 (s50h / island
                        :name (s50n4 / name :op1 "夏威夷"))
                    :ARG2 (s50j / country
                        :name (s50n5 / name :op1 "日本"))
                    :purpose (s50l / 还债-01
                        :ARG0 s50c
                        :aspect process)
                    :quote s50y
                    :aspect performance)
                :ARG2 (s50d / 庞大-01
                    :ARG0 (s50e / 数字
                        :mod (s50f / 国债)
                        :place s50k)
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op2 (s50t / 置于-01
        :ARG0 s50p
        :ARG1 (s50x / 新闻)
        :ARG2 (s50u / 头版
            :possessor (s50q / 报
                :mod (s50v / 该)))
        :mod (s50w / 并)
        :aspect performance)
    :op3 (s50s / 跟进-01
        :ARG0 (s50g / 媒体
            :quant (s50o / 许多)
            :mod (s50g2 / 网络))
        :ARG1 (s50h2 / 报导-01
            :aspect performance)
        :mod (s50aa / 也)
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51y / 形容-01
    :ARG0 (s51a / and
        :op1 (s51p / company
            :name (s51n / name :op1 "新华网"))
        :op2 (s51p2 / newspaper
            :name (s51n2 / name :op1 "《" :op2 "东森" :op3 "新闻" :op4 "报" :op5 "》"))
        :op3 (s51p3 / 网站
            :mod (s51m / company
                :name (s51n3 / name :op1 "中央" :op2 "电视台")))
        :op4 (s51e / 等))
    :ARG1 (s51b / and
        :op1 (s51c / have-reason-91
            :ARG1 (s51d / 开除-01
                :ARG0 (s51f / 官员
                    :mod (s51g / 安全)
                    :ARG3-of (s51h / have-org-role-91
                        :ARG2 (s51i / building
                            :name (s51n4 / name :op1 "美国" :op2 "白宫"))))
                :ARG1 (s51j / 实习生
                    :quant 1
                    :mod (s51k / 年轻)
                    :mod (s51l / 女))
                :quote s51y
                :aspect performance)
            :ARG2 (s51o / 引诱-01
                :ARG0 s51j
                :ARG1 (s51q / individual-person
                    :name (s51n5 / name :op1 "布什" :op2 "总统"))
                :manner (s51r / 进入-01
                    :ARG0 s51j
                    :ARG1 s51i
                    :aspect performance)
                :quote s51y
                :aspect performance))
        :op2 (s51s / 可能-01
            :ARG1 (s51t / identity-91
                :ARG1 (s51u / 操作者
                    :place (s51v / 幕后))
                :ARG2 (s51w / political-party
                    :name (s51n6 / name :op1 "美国" :op2 "民主党"))
                :quote s51y
                :aspect state)
            :aspect state))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :overlap s1i)
               (document-creation-time :before s1s)
               (document-creation-time :overlap s2s)
               (document-creation-time :before s3h)
               (document-creation-time :overlap s4s)
               (document-creation-time :overlap s4c)
               (document-creation-time :before s5c)
               (document-creation-time :before s6c)
               (s6c :after s7c)
               (s7c :after s8c)
               (document-creation-time :before s9d)
               (s9d :after s10d)
               (s10d :after s11s)
               (document-creation-time :before s12c)
               (document-creation-time :before s13c)
               (document-creation-time :before s15c)
               (document-creation-time :before s16b)
               (document-creation-time :before s18c)
               (document-creation-time :before s19b)
               (document-creation-time :before s20t)
               (document-creation-time :before s21p)
               (document-creation-time :overlap s22j)
               (document-creation-time :before s23s)
               (document-creation-time :before s25g)
               (document-creation-time :before s26r)
               (document-creation-time :before s27h)
               (s27h :after s28k)
               (document-creation-time :before s29d)
               (document-creation-time :before s31b)
               (document-creation-time :before s32l)
               (document-creation-time :before s33y)
               (document-creation-time :before s34y)
               (document-creation-time :before s35s)
               (document-creation-time :before s36y)
               (document-creation-time :before s37y)
               (document-creation-time :before s39k)
               (document-creation-time :before s40y)
               (document-creation-time :before s41i)
               (document-creation-time :before s42y)
               (document-creation-time :before s43c)
               (document-creation-time :before s44y)
               (document-creation-time :before s45d)
               (document-creation-time :before s47x)
               (document-creation-time :before s48a)
               (document-creation-time :before s49a)
               (document-creation-time :before s50y)
               (document-creation-time :before s51y))
    :modal ((root :modal author)
            (author :full-affirmative s1i)
            (author :full-affirmative s1s)
            (author :full-affirmative s1w)
            (author :full-affirmative s2s)
            (author :full-negative s2j)
            (author :full-affirmative s3h)
            (author :full-affirmative s4s)
            (author :full-affirmative s4c)
            (author :full-affirmative s5c)
            (author :full-affirmative s6c)
            (author :full-affirmative s7c)
            (author :full-affirmative s7q)
            (author :full-affirmative s7e)
            (author :full-affirmative s8c)
            (author :full-affirmative s9d)
            (author :full-affirmative s10d)
            (author :full-affirmative s11s)
            (author :full-affirmative s11g)
            (author :full-affirmative s12c)
            (s12c :full-affirmative s12t)
            (author :full-affirmative s12i)
            (author :full-affirmative s12w)
            (author :full-affirmative s13x)
            (author :full-affirmative s13c)
            (author :full-affirmative s14i)
            (author :partial-affirmative s15x)
            (author :partial-affirmative s15y)
            (author :full-affirmative s16b)
            (author :full-affirmative s16c)
            (author :full-affirmative s16r)
            (author :full-affirmative s17h)
            (author :full-affirmative s17y)
            (author :full-affirmative s18c)
            (author :full-affirmative s19b)
            (author :full-affirmative s20t)
            (author :full-affirmative s21p)
            (s21p :full-affirmative s21s)
            (author :full-affirmative s22j)
            (author :full-affirmative s23s)
            (s23s :full-affirmative s23v)
            (author :full-affirmative s24h)
            (author :full-affirmative s24x)
            (author :full-affirmative s24e)
            (author :full-affirmative s25g)
            (author :full-affirmative s26r)
            (author :full-affirmative s26h)
            (author :full-affirmative s26i)
            (author :full-negative s27h)
            (author :full-affirmative s28k)
            (author :full-affirmative s29d)
            (author :full-affirmative s29h)
            (author :full-affirmative s30i)
            (author :full-affirmative s31b)
            (s31b :partial-affirmative s31x)
            (s31b :partial-affirmative s31y)
            (author :full-affirmative s32l)
            (author :full-affirmative s32f)
            (author :full-affirmative s32p)
            (author :full-affirmative s33y)
            (author :full-affirmative s34y)
            (s34y :partial-affirmative s34t)
            (author :full-affirmative s35s)
            (author :full-affirmative s35y)
            (author :full-affirmative s35d)
            (author :full-affirmative s36y)
            (s36y :partial-affirmative s36g)
            (s36y :partial-affirmative s36s)
            (author :full-affirmative s37y)
            (s37y :partial-affirmative s37k)
            (author :full-affirmative s38i)
            (author :full-affirmative s39k)
            (author :full-affirmative s40y)
            (s40y :partial-affirmative s40t)
            (author :full-affirmative s40jc)
            (author :full-affirmative s40rn)
            (author :full-affirmative s41c)
            (author :full-affirmative s41i)
            (author :full-affirmative s42y)
            (s42y :partial-affirmative s42d)
            (s42y :partial-affirmative s42v)
            (author :full-affirmative s42aa)
            (author :full-affirmative s43c)
            (s43c :partial-affirmative s43j)
            (s43c :partial-affirmative s43d)
            (author :full-affirmative s44y)
            (s44y :partial-affirmative s44g)
            (author :full-affirmative s45d)
            (author :full-affirmative s46e)
            (author :full-affirmative s46c)
            (author :full-affirmative s46w)
            (author :full-affirmative s47x)
            (author :full-affirmative s47l)
            (author :full-affirmative s48a)
            (s48a :partial-affirmative s48d)
            (s48a :partial-affirmative s48x)
            (author :full-affirmative s49a)
            (s49a :partial-affirmative s49c)
            (author :full-affirmative s50y)
            (s50y :partial-affirmative s50m)
            (author :full-affirmative s50t)
            (author :full-affirmative s50s)
            (author :full-affirmative s51y)
            (s51y :partial-affirmative s51d)
            (s51y :partial-affirmative s51o)
            (s51y :partial-affirmative s51s))
    :coref ((s1p :same-entity s2p)
            (s2p :same-entity s3p)
            (s3p :same-entity s4p)
            (s4p :same-entity s5p)
            (s5p :same-entity s6p)
            (s6p :same-entity s7w)
            (s7w :same-entity s9p)
            (s9p :same-entity s11p)
            (s11p :same-entity s22p)
            (s22p :same-entity s27p)
            (s27p :same-entity s29p)
            (s7g :same-entity s7g)
            (s26x :same-entity s25x)
            (s31b :same-event s30n)
            (s32n :same-entity s31n)
            (s33x :same-entity s32n)
            (s34p :same-entity s36p)
            (s36p :same-entity s37p)
            (s37p :same-entity s40p)
            (s40p :same-entity s44p)
            (s44p :same-entity s49p)
            (s35k :same-entity s34k)
            (s40k :same-entity s35k)
            (s35p :same-entity s41j)
            (s35b :same-entity s41ac)
            (s43q :same-entity s42j)
            (s39p :same-entity s39p)))

### Gold annotation

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1n / newspaper
        :name (s1n2 / name
            :op1 "《"
            :op2 "世界"
            :op3 "新闻"
            :op4 "周报"
            :op5 "》"))
    :ARG2 (s1x / 小报
        :mod (s1x2 / 超市)
        :place (s1c / country
            :name (s1n3 / name
                :op1 "美国"))
        :ARG1-of (s1x3 / 发行-01
            :ARG1-of (s1x4 / 停止-01
                :mod (s1x6 / 已经)
                :aspect state)
            :aspect habitual)
        :quant 1
        :unit (s1x5 / 份)
        :ARG1-of (s1x7 / 闻名-01
            :reason (s1x8 / 报导-01
                :ARG0 s1x
                :ARG1 (s1a / and
                    :op1 (s1a2 / and
                        :op1 (s1x9 / 奇闻)
                        :op2 (s1x10 / 轶事))
                    :op2 (s1x11 / 传奇
                        :mod (s1x13 / 都会))
                    :op3 (s1x12 / 新闻
                        :mod (s1x14 / 恶搞)))
                :aspect habitual)
            :aspect state))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 综合-01
        :ARG0 (s2x2 / 周报
            :mod (s2x3 / 该))
        :ARG1 (s2a2 / and
            :op1 (s2x4 / 新闻
                :mod (s2x6 / 各式各样)
                :mod (s2x7 / 奇怪))
            :op2 (s2x5 / 专栏
                :mod s2x6
                :mod s2x7))
        :aspect habitual)
    :op2 (s2x8 / 经-01
        :ARG0 (s2x9 / 内容
            :quant (s2x10 / 许多)
            :mod (s2x11 / 其中))
        :ARG1 (s2x12 / 程序
            :ARG0-of (s2i2 / identity-91
                :ARG1 (s2x13 / 查证-01
                    :ARG1 (s2x14 / 新闻)
                    :aspect process))
            :mod (s2x15 / 一般))
        :mod (s2x16 / 都)
        :aspect process))

# ::snt 3
# sentence level graph:
(s3x / 拥有-01
    :ARG0 (s3x2 / 周报
        :mod (s3x3 / 该))
    :ARG1 (s3x4 / 节目
        :medium (s3x5 / 电视)
        :ARG0-of (s3x6 / 属-02
            :ARG1 s3x2
            :aspect state)
        :quant 1
        :unit (s3x7 / 个))
    :mod (s3x8 / 也)
    :temporal (s3x9 / 曾经)
    :duration (s3x10 / 短暂)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4x / 停刊-01
        :ARG0 (s4x5 / 纸本
            :part-of (s4n / newspaper
                :name (s4n2 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》")))
        :temporal (s4x3 / 目前)
        :mod (s4x4 / 已经)
        :aspect performance)
    :ARG2 (s4x2 / 继续-01
        :ARG1 (s4x6 / 发行-01
            :ARG1 (s4x7 / 网络版)
            :aspect habitual)
        :mod (s4x8 / 仍)
        :aspect activity))

# ::snt 5
# sentence level graph:
(s5x / 称为-01
    :ARG1 (s5x2 / 周报
        :mod (s5x3 / 该))
    :ARG2 (s5x4 / 报纸
        :ARG1-of (s5h / have-degree-91
            :ARG2 (s5x5 / 富-01
                :ARG1 (s5x6 / 创意)
                :aspect state)
            :ARG3 (s5x7 / 最))
        :temporal (s5x8 / 上
            :op1 (s5x9 / 历史
                :place (s5c / country
                    :name (s5n / name
                        :op1 "美国")))))
    :reason (s5x10 / 内容
        :possessor s5x2
        :mod (s5x11 / 荒诞不经))
    :aspect performance)

# ::snt 6
# sentence level graph:
(s6x / 创刊-01
    :ARG0 (s6n / newspaper
        :name (s6n2 / name
            :op1 "《"
            :op2 "世界"
            :op3 "新闻"
            :op4 "周报"
            :op5 "》"))
    :temporal (s6d / date-entity
        :year 1979)
    :aspect performance)

# ::snt 7
# sentence level graph:
(s7h / have-reason-91
    :ARG1 (s7h2 / have-purpose-91
        :ARG1 (s7x13 / 创立-01
            :ARG0 (s7i3 / individual-person
                :name (s7n5 / name
                    :op1 "格内洛索"
                    :op2 "·"
                    :op3 "波普")
                :ARG1-of (s7h3 / have-org-role-91
                    :ARG3 (s7x22 / 人
                        :ARG0-of (s7x23 / 创始-00
                            :aspect performance))))
            :ARG1 (s7x14 / 版面
                :mod (s7x15 / 黑白)
                :part-of (s7n3 / newspaper
                    :name (s7n4 / name
                        :op1 "《"
                        :op2 "世界"
                        :op3 "新闻"
                        :op4 "周报"
                        :op5 "》"))
                :ARG0-of (s7x17 / 容纳-01
                    :ARG1 (s7x18 / 文章
                        :mod (s7x19 / 那些)
                        :ARG0-of (s7x20 / 符合-01
                            :ARG1 (s7x21 / 标准
                                :possessor s7n)
                            :aspect state
                            :polarity -))
                    :aspect process))
            :aspect performance)
        :ARG2 (s7x8 / 运用-01
            :ARG1 (s7x10 / 印刷机
                :mod (s7x11 / 黑白)
                :ARG1-of (s7x12 / 遗留-01
                    :aspect performance))
            :manner (s7x9 / 充分)
            :aspect activity)
        :aspect state)
    :ARG2 (s7x / 改为-01
        :ARG1 (s7x4 / 版面
            :part-of (s7n / newspaper
                :name (s7n2 / name
                    :op1 "《"
                    :op2 "国家"
                    :op3 "询问"
                    :op4 "报"
                    :op5 "》")
                :ARG1-of (s7i2 / identity-91
                    :ARG2 (s7x5 / 小报
                        :mod (s7x6 / 旗下)
                        :mod (s7x7 / 八卦))))
            :mod (s7x16 / 黑白))
        :ARG2 (s7x2 / 版面
            :mod (s7x3 / 彩色))
        :aspect performance)
    :aspect state)

# ::snt 8
# sentence level graph:
(s8x / 成-01
    :ARG0 (s8x2 / 印刷-01
        :manner (s8x3 / 黑白)
        :aspect habitual)
    :ARG1 (s8x4 / 特色
        :possessor (s8x5 / 刊
            :mod (s8x6 / 该)))
    :mod (s8x7 / 也)
    :aspect performance)

# ::snt 9
# sentence level graph:
(s9x / 达到-01
    :ARG0 (s9x2 / 量
        :quant-of (s9x3 / 发行-01
            :ARG1 (s9n / newspaper
                :name (s9n2 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》")))
        :ARG1-of (s9h / have-quant-91
            :ARG2 1200000
            :unit (s9x4 / 份)))
    :temporal (s9d / date-entity
        :era 1980)
    :aspect performance)

# ::snt 10
# sentence level graph:
(s10x / 跌-01
    :ARG0 (s10x2 / 量
        :quant-of (s10x3 / 发行-01
            :ARG1 (s10x4 / 刊
                :mod (s10x5 / 该)))
        :ARG1-of (s10h / have-quant-91
            :ARG2 83000
            :unit (s10x7 / 份)))
    :temporal (s10d / date-entity
        :year 2007)
    :mod (s10x6 / 已经)
    :aspect performance)

# ::snt 11
# sentence level graph:
(s11b / but-91
    :ARG1 (s11x / 停止-01
        :ARG0 (s11c / company
            :name (s11n / name
                :op1 "美国"
                :op2 "媒体"
                :op3 "公司")
            :ARG1-of (s11i2 / identity-91
                :ARG2 (s11x6 / 公司
                    :mod (s11x7 / 母))))
        :ARG1 (s11x8 / 发行-01
            :ARG0 s11c
            :ARG1 (s11n2 / newspaper
                :name (s11n3 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》"))
            :aspect process)
        :temporal (s11d / date-entity
            :year 2007
            :month 7)
        :aspect performance)
    :ARG2 (s11x2 / 继续-01
        :ARG0 (s11x4 / 网络版
            :part-of (s11x5 / 周报))
        :ARG1 (s11x3 / 生存-01
            :ARG0 s11x4
            :aspect state)
        :temporal s11d
        :aspect activity))

# ::snt 12
# sentence level graph:
(s12b / but-91
    :ARG1 (s12a / and
        :op1 (s12x / 宣称-01
            :ARG0 (s12n / newspaper
                :name (s12n2 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》"))
            :ARG1 (s12h / have-mod-91
                :ARG1 (s12x4 / 报导-01
                    :aspect habitual)
                :ARG2 (s12x3 / 真实)
                :mod (s12x2 / 都)
                :aspect state
                :quote s12x)
            :aspect performance)
        :op2 (s12i3 / identity-91
            :ARG1 (s12x5 / 标语
                :possessor s12n)
            :ARG2 (s12x6 / 报导-01
                :ARG0 s12n
                :ARG1 (s12x8 / 事实)
                :mod (s12x7 / 只)
                :aspect habitual
                :quote s12i3)
            :aspect state))
    :ARG2 (s12i2 / identity-91
        :ARG1 (s12x9 / 目的
            :purpose-of (s12x10 / 报导-01
                :mod (s12x11 / 大部分)
                :aspect habitual))
        :ARG2 (s12x12 / 博君一笑)
        :aspect state))

# ::snt 13
# sentence level graph:
(s13a / and
    :op1 (s13x2 / 报导-01
        :ARG0 (s13p / person
            :refer-number plural
            :refer-person 3rd)
        :ARG1 (s13x4 / 题材
            :example (s13a2 / and
                :op1 (s13x5 / 外星人)
                :op2 (s13x6 / 航天员
                    :mod (s13x11 / 古代))
                :op3 (s13x7 / 旅行
                    :mod (s13x12 / 时间))
                :op4 (s13x8 / 大脚)
                :op5 (s13x9 / 欧帕兹)
                :op6 (s13x10 / 等)))
        :frequency (s13x3 / 经常)
        :aspect habitual)
    :op2 (s13x / 创造-01
        :ARG0 s13p
        :ARG1 (s13x13 / 人物
            :mod (s13x14 / 虚拟)
            :quant (s13x15 / 一些)
            :ARG0-of (s13x16 / 出现-01
                :ARG1 (s13x18 / 中
                    :op1 (s13x19 / 新闻
                        :possessor s13p))
                :frequency (s13x17 / 重复)
                :aspect habitual)
            :example (s13a3 / and
                :op1 (s13i2 / individual-person
                    :name (s13n / name
                        :op1 "蝙蝠"
                        :op2 "男孩"))
                :op2 (s13i3 / individual-person
                    :name (s13n2 / name
                        :op1 "外星人"
                        :op2 "P"
                        :op3 "'"
                        :op4 "Lod"))
                :op3 (s13x20 / 等)))
        :aspect performance
        :mod (s13x21 / 甚至)))

# ::snt 14
# sentence level graph:
(s14x / 算是-01
    :ARG0 (s14i2 / implicit-argument
        :ARG1-of (s14h / have-degree-91
            :ARG1 (s14x3 / 大)
            :ARG2 (s14x4 / 最)
            :ARG5 (s14x5 / 其中))
        :unit (s14x2 / 宗))
    :ARG1 (s14x6 / 活动-01
        :ARG0 (s14x7 / 外星人)
        :place (s14p / planet
            :name (s14n / name
                :op1 "地球"))
        :aspect activity)
    :aspect state)

# ::snt 15
# sentence level graph:
(s15x / 指-02
    :ARG1 (s15c / consecutive
        :op1 (s15x3 / 有-03
            :ARG0 (s15a / and
                :op1 (s15i2 / individual-person
                    :name (s15n / name
                        :op1 "希拉里"
                        :op2 "·"
                        :op3 "克林顿")
                    :ARG1-of (s15h / have-rel-role-91
                        :ARG3 (s15x6 / 第一夫人
                            :mod (s15x7 / 前)
                            :place (s15c2 / country
                                :name (s15n2 / name
                                    :op1 "美国")))))
                :op2 (s15x11 / 外星人
                    :name (s15n4 / name
                        :op1 "P"
                        :op2 "'"
                        :op3 "Lod")))
            :ARG1 (s15x4 / 关系
                :mod (s15x5 / 暧昧))
            :aspect state
            :quote s15x)
        :op2 (s15x2 / 领养-00
            :ARG0 s15i2
            :ARG1 (s15x9 / 宝宝
                :mod (s15x10 / 外星))
            :aspect performance
            :quote s15x))
    :aspect performance)

# ::snt 16
# sentence level graph:
(s16a / and
    :op1 (s16x / 报导-01
        :ARG0 (s16x4 / 刊
            :mod (s16x5 / 该))
        :ARG1 (s16x6 / 支持-01
            :ARG0 (s16x7 / 外星人)
            :ARG1 (s16x8 / 当-02
                :ARG0 (s16i2 / individual-person
                    :name (s16n / name
                        :op1 "布什"))
                :ARG1 (s16x9 / 总统))
            :aspect state)
        :quote s16x
        :temporal (s16e / event
            :name (s16n3 / name
                :op1 "2000"
                :op2 "年"
                :op3 "总统大选"))
        :aspect performance)
    :op2 (s16x2 / 注销-00
        :ARG0 s16x4
        :ARG1 (s16x10 / 照片
            :ARG1-of (s16x11 / 合成-01
                :aspect performance)
            :mod (s16x12 / 握手-01
                :ARG0 (s16x13 / 双方)
                :aspect process))
        :aspect performance)
    :op3 (s16x3 / 指-02
        :ARG0 s16x4
        :ARG1 (s16x14 / 当选-01
            :ARG0 (s16i3 / individual-person
                :name (s16n2 / name
                    :op1 "柯林顿"))
            :reason (s16x15 / 背书-00
                :ARG0 (s16x16 / 外星人)
                :aspect performance
                :quote s16x3)
            :temporal (s16d / date-entity
                :year 1992)
            :aspect performance
            :quote s16x3)
        :aspect performance))

# ::snt 17
# sentence level graph:
(s17b / but-91
    :ARG1 (s17x / 荒唐-01
        :ARG0 (s17x3 / 内容
            :part-of (s17x4 / 周报))
        :aspect state)
    :ARG2 (s17x2 / 有-06
        :ARG0 (s17x5 / 编辑
            :possessor s17x4)
        :ARG1 (s17x6 / 能力
            :ARG1-of (s17i2 / identity-91
                :ARG2 (s17x7 / 点出-01
                    :ARG0 s17x5
                    :ARG1 (s17a / and
                        :op1 (s17x8 / 荒谬-01
                            :ARG0 (s17x10 / 新闻
                                :ARG0-of (s17x11 / 真实-01
                                    :aspect state))
                            :aspect state)
                        :op2 (s17x9 / 可笑-01
                            :ARG0 s17x10
                            :aspect state))
                    :place (s17x12 / 标题)
                    :aspect habitual)
                :aspect state))
        :aspect state))

# ::snt 18
# sentence level graph:
(s18h / have-example-91
    :ARG1 (s18i2 / implicit-predicate)
    :ARG2 (s18x / 刊登-01
        :ARG0 (s18t / thing
            :refer-person 3rd
            :refer-number singular)
        :ARG1 (s18x2 / 位置
            :ARG0-of (s18x3 / 显著-01
                :aspect state))
        :ARG2 (s18p / publication
            :name (s18n / name
                :op1 "「"
                :op2 "苏联"
                :op3 "复制"
                :op4 "一万个"
                :op5 "希特勒"
                :op6 "」")
            :unit (s18x4 / 篇)
            :quant 1)
        :temporal (s18x5 / 争论-01
            :ARG0 (s18x6 / 世界
                :mod (s18x7 / 全))
            :ARG1 (s18x8 / 问题
                :mod (s18x9 / 道德)
                :topic (s18x10 / 人
                    :ARG1-of (s18x11 / 复制-01
                        :aspect process)))
            :aspect activity)
        :aspect performance))

# ::snt 19
# sentence level graph:
(s19h / have-reason-91
    :ARG1 (s19x / 报导-01
        :ARG0 (s19p / person
            :refer-number plural
            :refer-person 3rd)
        :ARG1 (s19p2 / publication
            :name (s19n / name
                :op1 "「"
                :op2 "美国"
                :op3 "买通"
                :op4 "外星人"
                :op5 "去"
                :op6 "追杀"
                :op7 "宾拉登"
                :op8 "」")
            :unit (s19x7 / 篇)
            :quant 1)
        :mod (s19x3 / 也
            :unit (s19x4 / 篇)
            :quant 1)
        :aspect performance)
    :ARG2 (s19x2 / 讽刺-01
        :ARG0 s19p
        :ARG1 (s19x5 / 政策
            :topic (s19x6 / 外交)
            :possessor (s19c / country
                :name (s19n2 / name
                    :op1 "美国")))
        :aspect performance))

# ::snt 20
# sentence level graph:
(s20x / 贴到-01
    :ARG0 (s20x2 / 者
        :ARG0-of (s20x3 / 好事-00
            :aspect state))
    :ARG1 (s20x4 / 墙上
        :place-of (s20x5 / 记者团
            :place (s20b / building
                :name (s20n / name
                    :op1 "美国"
                    :op2 "参议院"))))
    :ARG2 (s20x6 / 新闻
        :unit (s20x7 / 篇)
        :quant 1
        :part-of (s20x8 / 刊
            :mod (s20x9 / 该))
        :ARG1-of (s20i2 / identity-91
            :ARG2 (s20p / publication
                :name (s20n2 / name
                    :op1 "「"
                    :op2 "12"
                    :op3 "位"
                    :op4 "美国"
                    :op5 "参议员"
                    :op6 "是"
                    :op7 "外星人"
                    :op8 "！"
                    :op9 "」"))
            :aspect state))
    :aspect performance)

# ::snt 21
# sentence level graph:
(s21a / and
    :op1 (s21x / 批评-01
        :ARG0 (s21x3 / 记者
            :quant (s21x4 / 某些))
        :manner (s21x5 / 开玩笑-01
            :ARG0 s21x3
            :aspect state)
        :aspect state)
    :op2 (s21x2 / 道-01
        :ARG0 s21x3
        :ARG1 (s21x6 / 算-02
            :ARG0 (s21x7 / 新闻
                :mod (s21x8 / 该))
            :ARG1 (s21x9 / 外星人
                :place (s21g / government-organization
                    :name (s21n / name
                        :op1 "参议院"))
                :ARG0-of (s21x10 / 少-01
                    :ARG2 (s21o / or
                        :op1 3
                        :op2 4)
                    :mod (s21x12 / 至少)
                    :aspect state)
                :unit (s21x11 / 个))
            :aspect performance)
        :aspect state))

# ::snt 22
# sentence level graph:
(s22h / have-temporal-91
    :ARG1 (s22x / 坚持-01
        :ARG0 (s22n2 / newspaper
            :name (s22n / name
                :op1 "《"
                :op2 "世界"
                :op3 "新闻"
                :op4 "周报"
                :op5 "》")
            :mod (s22x3 / 只有))
        :ARG1 (s22x2 / 报导-01
            :ARG1 (s22x4 / 事件
                :ARG1-of (s22x5 / 忽略-01
                    :ARG0 (s22x6 / 媒体
                        :mod (s22x7 / 主流))
                    :aspect performance)
                :mod (s22x8 / 怪异)
                :topic (s22x9 / 新闻))
            :aspect habitual)
        :aspect state)
    :ARG2 (s22x11 / 转向-01
        :ARG0 (s22x16 / 小报
            :topic (s22x17 / 八卦)
            :mod (s22x18 / 其他)
            :manner (s22x19 / 纷纷))
        :ARG2 (s22x12 / 报导-01
            :ARG1 (s22a / and
                :op1 (s22x13 / 隐私
                    :possessor (s22x15 / 名人))
                :op2 (s22x14 / 八卦))
            :aspect habitual)
        :aspect performance))

# ::snt 23
# sentence level graph:
(s23x / 言-02
    :ARG0 (s23i2 / individual-person
        :name (s23n / name
            :op1 "马克"
            :op2 "·"
            :op3 "米勒")
        :ARG0-of (s23i3 / implicit-predicate
            :ARG1 (s23x5 / 新闻
                :part-of (s23x6 / 刊
                    :mod (s23x7 / 该))
                :quant (s23x8 / 数
                    :op1 100)
                :unit (s23x9 / 篇)
                :mod (s23x10 / 其中))))
    :ARG1 (s23x2 / 虚构-01
        :ARG1 (s23x3 / 新闻
            :mod (s23x4 / 这些)
            :refer-number plural)
        :aspect state
        :mod (s23p / percentage-entity
            :value 100))
    :aspect state)

# ::snt 24
# sentence level graph:
(s24b / but-91
    :ARG1 (s24h / have-mod-91
        :ARG1 (s24x / 内容)
        :ARG2 (s24x2 / 荒诞不经)
        :aspect state)
    :ARG2 (s24x3 / 遵循-01
        :ARG0 (s24x4 / 内容
            :part-of (s24x5 / 新闻
                :part-of (s24n2 / newspaper
                    :name (s24n / name
                        :op1 "世界"
                        :op2 "新闻"
                        :op3 "周报"))))
        :ARG1 (s24x7 / 格式
            :manner-of (s24x8 / 报导-01
                :ARG1 (s24x9 / 新闻)
                :aspect process)
            :ARG0-of (s24x10 / 有-03
                :ARG0-of (s24x11 / 用语
                    :ARG0-of (s24x12 / 常见-01
                        :aspect state)
                    :topic (s24x13 / 新闻)
                    :example (s24a / and
                        :op1 (s24x14 / 日期
                            :temporal-of (s24x15 / 报导-01
                                :aspect process))
                        :op2 (s24x16 / 来源
                            :source-of (s24x17 / 新闻))
                        :op3 (s24x18 / 说法
                            :source (s24x19 / 专家))))
                :aspect state))
        :manner (s24x6 / 严格)
        :aspect performance))

# ::snt 25
# sentence level graph:
(s25x / 告诉-01
    :ARG0 (s25x29 / 编辑
        :ARG3-of (s25h2 / have-org-role-91
            :ARG2 (s25x3 / 刊
                :mod (s25x4 / 该))))
    :ARG1 (s25h / have-reason-91
        :ARG1 (s25x5 / 必须-01
            :ARG0 (s25x6 / 新闻
                :ARG1-of (s25x7 / 写-01
                    :ARG0 s25i3
                    :aspect habitual))
            :ARG1 (s25x8 / 看-05
                :ARG0 (s25x18 / 有-04
                    :ARG1 (s25x19 / 事
                        :mod (s25x20 / 这么)
                        :unit (s25x28 / 回)
                        :quant 1)
                    :aspect state)
                :manner (s25x9 / 表面上)
                :aspect state)
            :aspect state)
        :ARG2 (s25x10 / 必须-01
            :ARG1 (s25x11 / 满足-01
                :ARG2 (s25a / and
                    :op1 (s25x13 / 者
                        :ARG0-of (s25x14 / 读-01
                            :manner (s25x15 / 认真)
                            :aspect habitual)
                        :mod (s25x27 / 一半))
                    :op2 (s25x16 / 者
                        :ARG0-of (s25x17 / 读-01
                            :aspect habitual)
                        :ARG0-of (s25x21 / 看-10
                            :ARG1 (s25x22 / 新闻
                                :mod (s25x25 / 这些)
                                :refer-number plural)
                            :ARG2 (s25x23 / 笑话)
                            :manner (s25x24 / 纯粹)
                            :aspect habitual)
                        :mod (s25x26 / 另一半)))
                :temporal (s25x12 / 同时)
                :aspect state)
            :aspect state)
        :aspect state)
    :ARG2 (s25i3 / individual-person
        :name (s25n / name
            :op1 "米勒"))
    :aspect state)

# ::snt 26
# sentence level graph:
(s26a / and
    :op1 (s26x / 回忆-01
        :ARG0 (s26x2 / 编辑
            :unit (s26x3 / 位)
            :quant 1)
        :ARG1 (s26x5 / 新闻
            :quant 1
            :unit (s26x6 / 个)
            :ARG1-of (s26i2 / identity-91
                :ARG2 (s26h / have-reason-91
                    :ARG1 (s26h2 / have-reason-91
                        :ARG1 (s26x22 / 追-01
                            :ARG0 (s26i3 / individual-person
                                :refer-person 3rd
                                :refer-number singular)
                            :ARG1 (s26x28 / 侏儒)
                            :aspect endeavor
                            :manner (s26x21 / 拿-03
                                :ARG0 s26i3
                                :ARG1 (s26x24 / 斧头)
                                :aspect performance
                                :quote s26x7)
                            :purpose (s26x23 / 跑-01
                                :ARG0 s26i3
                                :aspect endeavor
                                :quote s26x7)
                            :quote s26x7)
                        :ARG2 (s26x18 / 饿-01
                            :ARG0 s26i3
                            :ARG2-of (s26h3 / have-degree-91
                                :ARG3 (s26x19 / 太))
                            :reason (s26x20 / 节食-01
                                :ARG0 s26i3
                                :aspect state
                                :quote s26x7)
                            :aspect state
                            :quote s26x7))
                    :ARG2 (s26x8 / 看成-01
                        :ARG0 s26i3
                        :ARG1 s26x28
                        :ARG2 (s26x26 / 鸡)
                        :aspect state
                        :quote s26x7))))
        :manner (s26x4 / 曾
            :ARG1-of (s26x7 / 写-01
                :ARG0 s26x2
                :aspect performance))
        :temporal (s26x13 / 受访-01
            :ARG0 s26x2
            :aspect performance)
        :aspect performance)
    :op2 (s26b / but-91
        :ARG1 (s26x9 / 虚构-01
            :ARG1 s26x5
            :mod (s26x12 / 完全)
            :aspect performance)
        :ARG2 (s26x10 / 必须-01
            :ARG0 (s26x11 / 写成-01
                :ARG0 s26x2
                :ARG1 (s26x14 / 有-04
                    :ARG1 (s26x15 / 事
                        :mod (s26x16 / 那么)
                        :unit (s26x17 / 回))
                    :aspect state
                    :mod (s26x27 / 似乎))
                :aspect performance)
            :aspect state)))

# ::snt 27
# sentence level graph:
(s27x / 怀疑-01
    :ARG0 (s27n2 / newspaper
        :name (s27n / name
            :op1 "《"
            :op2 "世界"
            :op3 "新闻"
            :op4 "周报"
            :op5 "》"))
    :ARG1 (s27x2 / 真实性
        :possessor (s27x3 / 报导-01
            :ARG0 s27n2
            :aspect habitual))
    :manner (s27x4 / 公开)
    :temporal (s27x5 / 以前
        :op1 (s27d / date-entity
            :year 2004))
    :temporal (s27x6 / 从)
    :aspect state)

# ::snt 28
# sentence level graph:
(s28x / 开始-01
    :ARG0 (s28x2 / 刊
        :mod (s28x3 / 该))
    :ARG1 (s28x4 / 加注-00
        :ARG1 (s28x5 / 警语
            :ARG1-of (s28i2 / identity-91
                :ARG1-of (s28x6 / 抛开-01
                    :ARG0 (s28x7 / 者
                        :ARG0-of (s28x8 / 读-01))
                    :ARG1 (s28x9 / 信任-01
                        :ARG0 s28x7
                        :polarity -
                        :aspect process)
                    :temporal (s28x10 / 暂时)
                    :reason (s28x11 / 娱乐)
                    :aspect process
                    :mode imperative)))
        :aspect habitual)
    :temporal (s28x12 / 开始
        :op1 (s28d / date-entity
            :year 2004))
    :aspect activity)

# ::snt 29
# sentence level graph:
(s29h / have-reason-91
    :ARG1 (s29c / consecutive
        :op1 (s29x7 / 导致-01
            :ARG1 (s29a / and
                :op1 (s29x10 / 引用-01
                    :ARG0 (s29x12 / 媒体
                        :medium (s29x13 / 中文))
                    :ARG1 (s29x2 / 新闻)
                    :mod (s29x14 / 不明就里)
                    :aspect performance)
                :op2 (s29x11 / 报导-01
                    :ARG0 s29x12
                    :ARG1 s29x2
                    :mod s29x14
                    :aspect performance))
            :frequency (s29x9 / 有时)
            :aspect performance)
        :op2 (s29x8 / 成为-01
            :ARG0 (s29x17 / 报导-01
                :mod (s29x18 / 假)
                :topic (s29x19 / 飞碟
                    :possessor (s29x20 / 外星人))
                :mod (s29x21 / 特别))
            :ARG1 (s29x15 / 谣言
                :place (s29x16 / 网络))
            :aspect performance))
    :ARG2 (s29x3 / 有-04
        :ARG0 (s29x22 / 新闻
            :part (s29n / newspaper
                :name (s29n2 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》")))
        :ARG1 (s29x4 / 事
            :unit (s29x5 / 回)
            :mod (s29x6 / 这么))
        :aspect state
        :manner (s29x / 看-05
            :ARG0 s29x22
            :aspect state)))

# ::snt 30
# sentence level graph:
(s30x / 著名-01
    :ARG0 (s30x2 / 新闻
        :ARG1-of (s30i2 / identity-91
            :ARG2 (s30x3 / 怀孕-01
                :ARG0 (s30x4 / 木乃伊)
                :aspect process)))
    :mod (s30x5 / 其中)
    :ARG2-of (s30h / have-degree-91
        :ARG3 (s30x6 / 最))
    :aspect state)

# ::snt 31
# sentence level graph:
(s31x / 表示-01
    :ARG0 (s31x2 / 新闻
        :mod (s31x3 / 该))
    :ARG1 (s31c / consecutive
        :op1 (s31x4 / 响应-01
            :ARG0 (s31x6 / 木乃伊
                :unit (s31x7 / 个)
                :quant 1
                :ARG1-of (s31x8 / 出土-01
                    :aspect performance))
            :ARG1 (s31x9 / 呼唤-01
                :topic (s31x10 / 爱)
                :possessor (s31x11 / 人
                    :ARG0-of (s31x12 / 看守-01
                        :ARG1 (s31x13 / 博物馆)
                        :aspect habitual))
                :aspect performance
                :quote s31x)
            :aspect performance
            :quote s31x)
        :op2 (s31x5 / 怀-02
            :ARG0 s31x6
            :ARG1 (s31x15 / 孩子
                :possessor s31x11)
            :mod (s31x14 / 甚至)
            :aspect performance
            :quote s31x))
    :aspect performance)

# ::snt 32
# sentence level graph:
(s32a / and
    :op1 (s32x / 历经-01
        :ARG0 (s32x4 / 新闻
            :mod (s32x5 / 此))
        :ARG1 (s32a2 / and
            :op1 (s32x6 / 报导-01
                :ARG0 (s32n / newspaper
                    :name (s32n2 / name
                        :op1 "《"
                        :op2 "文汇报"
                        :op3 "》")
                    :place (s32c / city
                        :name (s32n3 / name
                            :op1 "香港")))
                :aspect performance)
            :op2 (s32x7 / 报导-01
                :ARG0 (s32n6 / newspaper
                    :name (s32n4 / name
                        :op1 "新浪网")
                    :place (s32c2 / country
                        :name (s32n5 / name
                            :op1 "中国")))
                :aspect performance)
            :op3 (s32x8 / 转寄-00
                :ARG1 (s32x9 / 信件
                    :quant (s32x10 / 大量))
                :aspect performance))
        :aspect performance)
    :op2 (s32x2 / 流传-01
        :ARG0 s32x4
        :degree intensifier
        :aspect state)
    :op3 (s32x3 / 评为-01
        :ARG1 s32x4
        :ARG2 (s32t / thing
            :ARG1-of (s32i2 / include-91
                :ARG2 (s32x11 / 新闻
                    :mod (s32x12 / 假)
                    :quant 10
                    :temporal (s32d / date-entity
                        :year 2002)
                    :ARG1-of (s32h / have-degree-91
                        :ARG2 (s32x13 / 大)))))
        :aspect performance))

# ::snt 33
# sentence level graph:
(s33x / 引用-01
    :ARG0 (s33n2 / newspaper
        :name (s33n / name
            :op1 "凤凰网"))
    :ARG1 (s33x2 / 新闻
        :mod (s33x3 / 该))
    :mod (s33x4 / 仍)
    :temporal (s33x5 / 直到
        :op1 (s33d / date-entity
            :year 2012))
    :aspect performance)

# ::snt 34
# sentence level graph:
(s34c / consecutive
    :op1 (s34x / 引用-01
        :ARG0 (s34n2 / newspaper
            :name (s34n3 / name
                :op1 "《"
                :op2 "大纪元"
                :op3 "时报"
                :op4 "》"))
        :ARG1 (s34i2 / implicit-argument)
        :aspect performance)
    :op2 (s34x2 / 报导-01
        :ARG0 s34n2
        :ARG1 (s34x3 / 拍-01
            :ARG0 (s34g / government-organization
                :name (s34n / name
                    :op1 "NASA"))
            :ARG1 (s34x4 / 天国
                :place (s34x5 / 宇宙))
            :ARG2 (s34x6 / 照片
                :unit (s34x7 / 张)
                :quant 1)
            :temporal (s34d / date-entity
                :year 1993)
            :aspect performance
            :quote s34x2)
        :aspect performance))

# ::snt 35
# sentence level graph:
(s35a / and
    :op1 (s35x4 / 摄-00
        :ARG0 (s35g / government-organization
            :name (s35n2 / name
                :op1 "NASA"))
        :ARG2 (s35x7 / 照
            :unit (s35x8 / 张)
            :mod (s35x9 / 这)
            :topic (s35x10 / 城市
                :ARG0-of (s35x11 / 散发-01
                    :ARG1 (s35x13 / 光芒
                        :mod (s35x14 / 璀璨))
                    :aspect state
                    :place (s35x12 / 黑暗中))
                :mod (s35x24 / 天国)))
        :instrument (s35p / product
            :name (s35n / name
                :op1 "哈伯"
                :op2 "望远镜"))
        :temporal (s35x5 / 前
            :op1 (s35t / temporal-quantity
                :quant 16
                :unit (s35x6 / 年)))
        :aspect performance
        :mod (s35x15 / 据传))
    :op2 (s35x / 引起-01
        :ARG0 (s35x3 / 照)
        :ARG1 (s35x16 / 兴趣
            :possessor (s35i3 / individual-person
                :name (s35n3 / name
                    :op1 "柯林顿")
                :ARG1-of (s35h / have-org-role-91
                    :ARG2 (s35c / country
                        :name (s35n4 / name
                            :op1 "美国"))
                    :ARG3 (s35x17 / 总统
                        :mod (s35x18 / 前)))))
        :aspect performance)
    :op3 (s35x2 / 请求-01
        :ARG0 (s35i4 / individual-person
            :name (s35n5 / name
                :op1 "若望"
                :op2 "·"
                :op3 "保禄"
                :op4 "二世")
            :ARG1-of (s35h2 / have-org-role-91
                :ARG3 (s35x19 / 教宗))
            :ARG0-of (s35x20 / 故-01
                :aspect state))
        :ARG2 (s35x21 / 看-02
            :ARG0 s35i4
            :ARG1 s35x3
            :aspect process)
        :mod (s35x22 / 还)
        :temporal (s35x23 / 曾)
        :aspect performance))

# ::snt 36
# sentence level graph:
(s36a2 / and
    :op1 (s36x / 引用-01
        :ARG0 (s36n6 / newspaper
            :name (s36n7 / name
                :op1 "《"
                :op2 "大纪元"
                :op3 "时报"
                :op4 "》"))
        :ARG1 (s36i4 / implicit-argument)
        :aspect performance)
    :ARG1 (s36x2 / 报导-01
        :ARG0 s36n6
        :ARG1 (s36a / and
            :op1 (s36x14 / 公布-01
                :ARG0 (s36i2 / individual-person
                    :name (s36n5 / name
                        :op1 "克芬德"
                        :op2 "·"
                        :op3 "路丁"
                        :op4 "博士")
                    :ARG1-of (s36i3 / identity-91
                        :ARG2 (s36x17 / 天文学家
                            :place (s36c2 / country
                                :name (s36n4 / name
                                    :op1 "美国"))
                            :quant 1
                            :unit (s36x18 / 位))))
                :ARG1 (s36t / thing
                    :ARG1-of (s36x15 / 发现-01
                        :ARG0 s36i2
                        :aspect performance)
                    :ARG0-of (s36x16 / 惊人-01
                        :aspect state))
                :temporal (s36d2 / date-entity
                    :year 1995)
                :aspect performance
                :quote s36x2)
            :op2 (s36x3 / 声称-01
                :ARG0 s36i2
                :ARG1 (s36x4 / 看到-01
                    :ARG0 s36i2
                    :ARG1 (s36x7 / 飞行-01
                        :ARG0 (s36x10 / 轰炸机
                            :place (s36c / country
                                :name (s36n3 / name
                                    :op1 "美国"))
                            :quant 4
                            :unit (s36x11 / 架)
                            :ARG0-of (s36x12 / 失踪-01
                                :temporal (s36d / date-entity
                                    :era (s36x13 / 二战))
                                :aspect state
                                :quote s36x2))
                        :place (s36x8 / 空域
                            :part-of (s36p2 / planet
                                :name (s36n2 / name
                                    :op1 "火星")))
                        :manner (s36x9 / 编队)
                        :aspect activity
                        :quote s36x2)
                    :manner (s36x5 / 意外)
                    :temporal (s36x6 / 观察-01
                        :ARG0 (s36s / s36i2)
                        :ARG1 (s36p / planet
                            :name (s36n / name
                                :op1 "火星")))
                    :aspect performance
                    :quote s36x2)
                :quote s36x2
                :aspect performance))
        :aspect performance))

# ::snt 37
# sentence level graph:
(s37a / and
    :op1 (s37a2 / and
        :op1 (s37x / 引用-01
            :ARG0 (s37n2 / newspaper
                :name (s37n4 / name
                    :op1 "《"
                    :op2 "大纪元"
                    :op3 "时报"
                    :op4 "》"))
            :aspect performance)
        :op2 (s37x3 / 报导-01
            :ARG0 s37n2
            :aspect performance))
    :op2 (s37x2 / 刊载-01
        :ARG0 (s37n / newspaper)
        :ARG1 (s37x6 / 照片
            :ARG0-of (s37x7 / 酷似-01
                :ARG1 (s37x8 / 脸庞
                    :mod (s37x9 / 狰狞)
                    :part-of (s37x10 / 撒旦魔))
                :aspect state)
            :topic (s37x11 / 上空
                :part-of (s37c / city
                    :name (s37n3 / name
                        :op1 "巴格达")))
            :quant 1
            :unit (s37x12 / 张))
        :manner (s37x4 / 篇幅
            :mod (s37x5 / 大))
        :aspect performance))

# ::snt 38
# sentence level graph:
(s38i2 / identity-91
    :ARG1 (s38x / 标题
        :mod (s38x2 / 大)
        :part-of (s38x3 / 文
            :mod (s38x4 / 该)))
    :ARG2 (s38x5 / 出现-01
        :ARG0 (s38c / country
            :name (s38n / name
                :op1 "伊拉克"))
        :ARG1 (s38x6 / 脸庞
            :part (s38x7 / 撒旦魔))
        :aspect state)
    :aspect state)

# ::snt 39
# sentence level graph:
(s39x / 刊登-01
    :ARG1 (s39x7 / 右下角
        :part (s39x8 / 文
            :mod (s39x9 / 该)))
    :ARG2 (s39x2 / 照片
        :topic (s39i2 / individual-person
            :name (s39n / name
                :op1 "萨达姆")
            :ARG1-of (s39h / have-org-role-91
                :ARG2 (s39c / country
                    :name (s39n2 / name
                        :op1 "伊拉克"))
                :ARG3 (s39x3 / 总统
                    :mod (s39x4 / 前)))))
    :manner (s39x5 / 特意)
    :temporal (s39x6 / 同时)
    :aspect performance)

# ::snt 40
# sentence level graph:
(s40x / 引用-01
    :ARG0 (s40n / newspaper
        :name (s40n2 / name
            :op1 "《"
            :op2 "大纪元"
            :op3 "时报"
            :op4 "》"))
    :ARG1 (s40x2 / 报导-01
        :ARG1 (s40a / and
            :op1 (s40x37 / 拍到-01
                :ARG0 (s40g / government-organization
                    :name (s40n5 / name
                        :op1 "NASA"))
                :ARG1 (s40x38 / 卫星云图
                    :topic (s40p2 / planet
                        :name (s40n4 / name
                            :op1 "地球"))
                    :quant 1
                    :unit (s40x39 / 张))
                :aspect performance
                :quote s40x2)
            :op2 (s40x31 / 现-01
                :ARG0 (s40x36 / 上面)
                :ARG1 (s40x33 / 脸孔
                    :part (s40x34 / 撒旦)
                    :mod (s40x35 / 邪恶))
                :manner (s40x32 / 惊)
                :aspect state
                :quote s40x2)
            :op3 (s40x25 / 覆盖-01
                :ARG0 (s40x28 / 脸
                    :mod (s40x29 / 这)
                    :unit (s40x30 / 张))
                :ARG1 (s40p / planet
                    :name (s40n3 / name
                        :op1 "地球")
                    :quant 0.5
                    :unit (s40x27 / 颗))
                :mod (s40x26 / 整整)
                :aspect state
                :quote s40x2)
            :op4 (s40x20 / 吓坏-01
                :ARG0 (s40x23 / 表情
                    :mod (s40x24 / 龇牙裂嘴))
                :ARG1 (s40x21 / 人
                    :quant (s40x22 / 许多))
                :aspect state
                :quote s40x2)
            :op5 (s40b / but-91
                :ARG1 (s40x7 / 认为-02
                    :ARG0 (s40a2 / and
                        :op1 (s40x18 / 专家
                            :quant (s40x19 / 许多))
                        :op2 (s40x15 / 员
                            :ARG0-of (s40x16 / 观测-01
                                :aspect process
                                :manner (s40x17 / 独立))
                            :quant s40x27))
                    :ARG1 s40x7
                    :ARG2 (s40x9 / 预兆
                        :mod (s40x10 / 强大)
                        :topic (s40x11 / 来临-01
                            :ARG0 (s40x13 / 末日
                                :mod (s40x14 / 世界))
                            :temporal (s40x12 / 即将)
                            :aspect process
                            :quote s40x27))
                    :manner (s40x8 / 一致-01)
                    :aspect state
                    :quote s40x2)
                :ARG2 (s40x3 / 坚称-01
                    :ARG0 (s40s3 / s40g)
                    :ARG1 (s40x4 / 纯属-01
                        :ARG1 (s40x6 / 一切)
                        :ARG2 (s40x5 / 巧合)
                        :aspect state
                        :quote s40x27)
                    :aspect state
                    :quote (s40s / s40x27))))
        :aspect performance)
    :aspect performance)

# ::snt 41
# sentence level graph:
(s41b / but-91
    :ARG1 (s41x / 要求-03
        :ARG0 (s41i2 / individual-person
            :name (s41n / name
                :op1 "柯林顿")
            :ARG1-of (s41h / have-org-role-91
                :ARG2 (s41c / country
                    :name (s41n2 / name
                        :op1 "美国"))
                :ARG3 (s41x3 / 总统
                    :mod (s41x4 / 前))))
        :ARG1 (s41c2 / consecutive
            :op1 (s41x5 / 复制-01
                :ARG1 (s41x7 / 照片)
                :aspect performance
                :quote s41i6)
            :op2 (s41x6 / 给-01
                :ARG1 s41x7
                :ARG2 (s41x8 / 人物
                    :mod (s41x9 / 宗教)
                    :ARG0-of (s41x10 / 具-01
                        :ARG1 (s41x11 / 影响力)
                        :aspect state)
                    :example (s41a / and
                        :op1 (s41i3 / individual-person
                            :name (s41n3 / name
                                :op1 "葛培理"
                                :op2 "牧师"))
                        :op2 (s41i4 / individual-person
                            :name (s41n4 / name
                                :op1 "教宗"
                                :op2 "若望"
                                :op3 "保禄"
                                :op4 "二世"))
                        :op3 (s41x12 / 等)))
                :aspect performance
                :quote s41i6))
        :aspect performance
        :quote (s41i6 / implicit-predicate))
    :ARG2 (s41x2 / 认为-01
        :ARG0 (s41x13 / 当局)
        :ARG1 (s41x14 / 具-01
            :ARG0 s41x7
            :ARG1 (s41x15 / 意义
                :mod (s41x16 / 任何))
            :aspect state
            :polarity -)
        :aspect state
        :quote s41i6))

# ::snt 42
# sentence level graph:
(s42x / 引用-01
    :ARG0 (s42a / and
        :op1 (s42n / newspaper
            :name (s42n2 / name
                :op1 "人民报"))
        :op2 (s42n3 / newspaper
            :name (s42n4 / name
                :op1 "大纪元"
                :op2 "时报"))
        :op3 (s42n5 / newspaper
            :name (s42n6 / name
                :op1 "新唐人"
                :op2 "电视")))
    :ARG1 (s42x2 / 报导-01
        :ARG1 (s42h / have-reason-91
            :ARG1 (s42x3 / 引起-01
                :ARG1 (s42x4 / 轩然大波)
                :aspect performance)
            :ARG2 (s42a2 / and
                :op1 (s42x5 / 发现-01
                    :ARG1 (s42x8 / 芯片
                        :ARG1-of (s42x9 / 植入-00
                            :ARG0 (s42x10 / 外星人)
                            :aspect performance))
                    :place (s42x11 / 上
                        :op1 (s42x12 / 头骨
                            :part (s42i2 / individual-person
                                :name (s42n7 / name
                                    :op1 "拿破仑"))))
                    :aspect performance)
                :op2 (s42x6 / 达-01
                    :ARG0 (s42p / person
                        :temporal (s42x15 / 现代))
                    :ARG1 (s42x13 / 技术
                        :manner-of (s42x14 / 制造-01
                            :ARG1 s42x8
                            :aspect performance))
                    :polarity -
                    :aspect state)
                :op3 (s42x7 / 制造-01
                    :ARG0 (s42x17 / 外星人
                        :mod (s42x16 / 只有))
                    :aspect performance)))
        :aspect performance)
    :aspect performance)

# ::snt 43
# sentence level graph:
(s43x / 称-02
    :ARG0 (s43i2 / individual-person
        :name (s43n / name
            :op1 "弗拉季米尔"
            :op2 "．"
            :op3 "阿扎扎")
        :ARG1-of (s43h / have-org-role-91
            :ARG2 (s43a / academic-organization
                :name (s43n2 / name
                    :op1 "俄罗斯"
                    :op2 "应用"
                    :op3 "飞碟学"
                    :op4 "学会"))
            :ARG3 (s43x17 / 会长))
        :ARG1-of (s43h2 / have-org-role-91
            :ARG2 (s43a2 / academic-organization
                :name (s43n3 / name
                    :op1 "俄罗斯"
                    :op2 "科学院"))
            :ARG3 (s43x3 / 院士)))
    :ARG1 (s43c / consecutive
        :op1 (s43x4 / 检查-01
            :ARG0 (s43x5 / 科学家
                :place (s43c2 / country
                    :name (s43n4 / name
                        :op1 "法国")))
            :ARG1 (s43x7 / 遗骸
                :part-of (s43i3 / individual-person
                    :name (s43n5 / name
                        :op1 "拿破仑")))
            :temporal (s43x6 / 曾)
            :manner (s43x8 / 秘密)
            :aspect performance
            :quote s43x)
        :op2 (s43x9 / 发现-01
            :ARG0 s43x5
            :ARG1 (s43x10 / 芯片
                :mod (s43x11 / 神秘)
                :ARG1-of (s43x12 / 解释-01
                    :aspect process
                    :quote s43x
                    :manner (s43x16 / 无法))
                :quant 1
                :unit (s43x13 / 枚)
                :place (s43x14 / 中
                    :op1 (s43x15 / 头骨
                        :part-of (s43i4 / individual-person
                            :name (s43n6 / name
                                :op1 "拿破仑")))))
            :aspect performance
            :quote s43x))
    :aspect performance)

# ::snt 44
# sentence level graph:
(s44x / 引用-01
    :ARG0 (s44n / newspaper
        :name (s44n2 / name
            :op1 "《"
            :op2 "大纪元"
            :op3 "时报"
            :op4 "》"))
    :ARG1 (s44x2 / 报导-01
        :ARG1 (s44x3 / 公布-01
            :ARG0 (s44x17 / 科学家
                :place (s44c2 / country-region
                    :name (s44n6 / name
                        :op1 "前"
                        :op2 "苏联")))
            :ARG1 (s44x4 / 消息
                :ARG1-of (s44i3 / identity-91
                    :ARG2 (s44x5 / 停放-01
                        :ARG1 (s44x11 / 轰炸机
                            :place (s44c / country
                                :name (s44n5 / name
                                    :op1 "美国"))
                            :temporal (s44d2 / date-entity
                                :era (s44x12 / 二战时期))
                            :unit (s44x13 / 架)
                            :quant 1
                            :mod (s44x14 / 重型))
                        :ARG2 (s44x6 / 中
                            :op1 (s44x7 / 口
                                :part (s44x8 / 火山
                                    :place (s44x9 / 一面
                                        :part (s44p / planet
                                            :name (s44n4 / name
                                                :op1 "月球")
                                            :ARG0-of (s44x10 / 背-01
                                                :ARG1 (s44p2 / planet
                                                    :name (s44n3 / name
                                                        :op1 "地球"))
                                                :quote s44x2
                                                :aspect state))))))
                        :quote s44x2
                        :aspect state))
                :unit (s44x15 / 条)
                :quant 1
                :ARG0-of (s44x16 / 惊人
                    :degree intensifier))
            :quote s44x2
            :aspect performance
            :temporal (s44d / date-entity
                :year 1987))
        :aspect performance)
    :aspect performance)

# ::snt 45
# sentence level graph:
(s45x / 得知-01
    :ARG0 (s45x2 / 科学家
        :place (s45c / country-region
            :name (s45n / name
                :op1 "前"
                :op2 "苏联")))
    :ARG1 (s45x3 / 消息
        :mod (s45x4 / 这个))
    :ARG2 (s45x5 / 照片
        :quant 1
        :unit (s45x6 / 组)
        :ARG1-of (s45x7 / 发回-01
            :ARG3 (s45x8 / 卫星
                :ARG0-of (s45x9 / 人造-01
                    :aspect state))
            :aspect performance
            :quote s45i2))
    :aspect performance
    :quote (s45i2 / implicit-predicate))

# ::snt 46
# sentence level graph:
(s46x / 显示-01
    :ARG0 (s46x2 / 照片)
    :ARG1 (s46a / and
        :op1 (s46e / exist-91
            :ARG0 (s46a2 / and
                :op1 (s46x3 / 上
                    :op1 (s46x5 / 机身
                        :part-of (s46x6 / 飞机
                            :mod (s46x7 / 这)
                            :unit (s46x8 / 架))))
                :op2 (s46x4 / 上
                    :op1 (s46x9 / 机翼
                        :part-of s46x6)))
            :ARG1 (s46x17 / 标志
                :topic (s46a3 / armed-organization
                    :name (s46n / name
                        :op1 "美国"
                        :op2 "空军")))
            :aspect state
            :quote s46i2)
        :op2 (s46b / but-91
            :ARG1 (s46x14 / 完好-01
                :ARG0 (s46x15 / 机体)
                :mod (s46x16 / 依然)
                :aspect state
                :quote s46i2)
            :ARG2 (s46x10 / 破坏-01
                :ARG0 (s46x11 / 陨石)
                :ARG1 (s46x12 / 地方
                    :quant (s46x13 / 有些)
                    :part-of s46x6)
                :aspect performance
                :quote s46i2)))
    :aspect state
    :quote (s46i2 / implicit-predicate))

# ::snt 47
# sentence level graph:
(s47b / but-91
    :ARG1 (s47x / 消失-01
        :ARG0 (s47x2 / 飞机
            :mod (s47x3 / 这)
            :unit (s47x4 / 机))
        :place (s47x5 / 山
            :place (s47p / planet
                :name (s47n / name
                    :op1 "月球")))
        :manner (s47x6 / 神秘)
        :mod (s47x7 / 竟然)
        :cause-of (s47x8 / 大惑不解-01
            :ARG0 (s47x9 / 科学家
                :refer-number plural)
            :aspect state
            :quote s47i2)
        :temporal (s47d / date-entity
            :year 1988
            :month 7)
        :aspect performance
        :quote (s47i2 / implicit-predicate)))

# ::snt 48
# sentence level graph:
(s48x / 引用-01
    :ARG0 (s48n / newspaper
        :name (s48n2 / name
            :op1 "环球网"))
    :ARG1 (s48x2 / 报导-01
        :ARG1 (s48h / have-reason-91
            :ARG1 (s48x14 / 诅咒-01
                :ARG0 (s48x15 / 人
                    :mod (s48e2 / ethnic-group
                        :name (s48n7 / name
                            :op1 "犹太")))
                :ARG1 s48i3
                :quote s48x2
                :aspect performance)
            :ARG2 (s48x3 / 拒绝-01
                :ARG0 (s48i3 / individual-person
                    :name (s48n6 / name
                        :op1 "约瑟夫"
                        :op2 "·"
                        :op3 "肯尼迪"))
                :ARG1 (s48x7 / 派发-01
                    :ARG1 (s48x13 / 签证)
                    :ARG2 (s48x8 / 人
                        :unit (s48x9 / 名)
                        :quant 500
                        :ARG1-of (s48x10 / 送进-01
                            :ARG1 (s48x11 / 集中营
                                :mod (s48p / political-party
                                    :name (s48n4 / name
                                        :op1 "纳粹"))
                                :mod (s48x12 / 死亡))
                            :quote s48x2
                            :aspect performance)
                        :mod (s48e / ethnic-group
                            :name (s48n5 / name
                                :op1 "犹太")))
                    :quote s48x2
                    :aspect process)
                :quote s48x2
                :aspect performance
                :temporal (s48x4 / 任-01
                    :ARG0 (s48s / s48i3)
                    :ARG1 (s48x5 / 大使
                        :ARG0-of (s48x6 / 驻-01
                            :ARG1 (s48c / country
                                :name (s48n3 / name
                                    :op1 "英国"))))
                    :quote s48x2
                    :aspect performance
                    :temporal (s48d / date-entity
                        :decade 30
                        :century 20))))
        :aspect performance)
    :aspect performance)

# ::snt 49
# sentence level graph:
(s49x / 引用-01
    :ARG0 (s49a / and
        :op1 (s49n / newspaper
            :name (s49n2 / name
                :op1 "《"
                :op2 "大纪元"
                :op3 "时报"
                :op4 "》"))
        :op2 (s49n3 / newspaper
            :name (s49n4 / name
                :op1 "《"
                :op2 "自由"
                :op3 "时报"
                :op4 "》")))
    :ARG1 (s49x2 / 报导-01
        :ARG1 (s49a2 / and
            :op1 (s49x20 / 据-02
                :ARG1 (s49x21 / 报导-01
                    :ARG0 (s49n9 / newspaper
                        :name (s49n10 / name
                            :op1 "美国"
                            :op2 "世界"
                            :op3 "新闻"
                            :op4 "周报")))
                :aspect state)
            :op2 (s49x3 / 传-01
                :ARG1 (s49x4 / 下令-01
                    :ARG0 (s49i3 / individual-person
                        :name (s49n8 / name
                            :op1 "宾拉登")
                        :ARG1-of (s49i4 / identity-91
                            :ARG2 (s49x18 / 首脑
                                :mod (s49x19 / 恐怖-01))))
                    :ARG1 (s49x5 / 美女
                        :ARG0-of (s49x6 / 勾引-01
                            :ARG1 (s49x15 / 大兵
                                :place (s49c / country
                                    :name (s49n6 / name
                                        :op1 "美国")))
                            :quote s49x2
                            :aspect process
                            :purpose (s49x7 / 传播-01
                                :ARG1 (s49x10 / 绝症
                                    :mod (s49x11 / 世纪))
                                :ARG2 (s49s / s49x13)
                                :quote s49x2
                                :aspect process
                                :purpose (s49x8 / 削弱-01
                                    :ARG1 (s49x9 / 战力
                                        :possessor (s49a3 / armed-organization
                                            :name (s49n5 / name
                                                :op1 "美军")))
                                    :quote s49x2
                                    :aspect process))
                            :mod (s49x12 / 专门)
                            :place (s49x13 / 酒吧)
                            :place (s49x14 / 夜总会))
                        :unit (s49x16 / 名)
                        :quant 8000
                        :ARG0-of (s49x17 / 染-02
                            :ARG1 (s49d / disease
                                :name (s49n7 / name
                                    :op1 "艾滋"))
                            :quote s49x2
                            :aspect process))
                    :quote s49x2
                    :aspect performance)
                :quote s49x2
                :aspect state))
        :aspect performance)
    :aspect performance)

# ::snt 50
# sentence level graph:
(s50a / and
    :op1 (s50x / 引用-01
        :ARG0 (s50n / newspaper
            :name (s50n2 / name
                :op1 "《"
                :op2 "时代"
                :op3 "商报"
                :op4 "》"))
        :ARG1 (s50x4 / 报导-01
            :ARG1 (s50h / have-reason-91
                :ARG1 (s50x5 / 卖-01
                    :ARG0 (s50i3 / individual-person
                        :name (s50n6 / name
                            :op1 "布什")
                        :ARG1-of (s50h2 / have-org-role-91
                            :ARG2 (s50c2 / country
                                :name (s50n5 / name
                                    :op1 "美国"))
                            :ARG3 (s50x7 / 总统)))
                    :ARG1 (s50s / state
                        :name (s50n4 / name
                            :op1 "夏威夷"))
                    :ARG2 (s50c / country
                        :name (s50n3 / name
                            :op1 "日本"))
                    :quote s50x4
                    :aspect process
                    :purpose (s50x6 / 还债-01
                        :quote s50x4
                        :aspect process))
                :ARG2 (s50x15 / 庞大-01
                    :ARG0 (s50x16 / 数字
                        :topic (s50x17 / 国债
                            :possessor (s50c3 / country
                                :name (s50n7 / name
                                    :op1 "美国"))))))
            :aspect performance)
        :aspect performance)
    :op2 (s50x2 / 置-01
        :ARG1 (s50x8 / 新闻)
        :ARG2 (s50x9 / 头版
            :part s50n)
        :aspect state)
    :op3 (s50x3 / 跟进-02
        :ARG0 (s50x12 / 媒体
            :medium (s50x13 / 网络)
            :quant (s50x14 / 许多))
        :ARG1 (s50x10 / 报导-01
            :aspect performance)
        :mod (s50x11 / 也)
        :aspect performance))

# ::snt 51
# sentence level graph:
(s51x / 引用-01
    :ARG0 (s51a / and
        :op1 (s51n / newspaper
            :name (s51n2 / name
                :op1 "新华网"))
        :op2 (s51n3 / newspaper
            :name (s51n4 / name
                :op1 "《"
                :op2 "东森"
                :op3 "新闻"
                :op4 "报"
                :op5 "》"))
        :op3 (s51n5 / newspaper
            :name (s51n6 / name
                :op1 "中央"
                :op2 "电视台"
                :op3 "网站"))
        :op4 (s51x2 / 等))
    :ARG1 (s51x3 / 报导-01
        :ARG0-of (s51x4 / 形容-01
            :ARG1 (s51h / have-reason-91
                :ARG1 (s51x5 / 开除-01
                    :ARG0 (s51x9 / 官员
                        :mod (s51x10 / 安全)
                        :place (s51b / building
                            :name (s51n7 / name
                                :op1 "白宫")
                            :place (s51c / country
                                :name (s51n8 / name
                                    :op1 "美国"))))
                    :ARG1 (s51x6 / 实习生
                        :mod (s51x7 / 女)
                        :mod (s51x8 / 年轻)
                        :quant 1)
                    :aspect performance
                    :quote s51x3)
                :ARG2 (s51a2 / and
                    :op1 (s51x11 / 进入-01
                        :ARG0 s51x6
                        :ARG1 s51b
                        :purpose (s51x12 / 引诱-01
                            :ARG0 s51x6
                            :ARG1 (s51i3 / individual-person
                                :name (s51n9 / name
                                    :op1 "布什总统"))
                            :aspect process
                            :quote s51x3)
                        :aspect performance
                        :quote s51x3)
                    :op2 (s51i2 / identity-91
                        :ARG1 (s51x13 / 者
                            :ARG0-of (s51x14 / 操作-01
                                :place (s51x15 / 幕后)
                                :aspect performance))
                        :ARG2 (s51p / political-party
                            :name (s51n10 / name
                                :op1 "美国"
                                :op2 "民主党"))
                        :aspect state
                        :quote s51x3)))
            :aspect performance)
        :aspect performance)
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x3)
        (s1x3 :overlap s1x4)
        (s1x7 :contained s1x3)
        (s1x3 :overlap s1x8)
        (document-creation-time :before s2x)
        (s2x :overlap s2x8)
        (s2x8 :overlap s2x13)
        (document-creation-time :before s3x)
        (s3x :overlap s3x6)
        (document-creation-time :depends-on s4x)
        (s4x :overlap s4x2)
        (s4x2 :overlap s4x6)
        (document-creation-time :depends-on s5x)
        (s5x :overlap s5x5)
        (document-creation-time :before s6d)
        (s6d :overlap s6x)
        (document-creation-time :before s7x13)
        (s7x13 :overlap s7x23)
        (s7x13 :overlap s7x17)
        (s7x17 :overlap s7x20)
        (s7x13 :overlap s7x8)
        (s7x8 :before s7x12)
        (s7x13 :before s7x)
        (s7x13 :overlap s8x)
        (s8x :overlap s8x2)
        (document-creation-time :before s9d)
        (s9d :overlap s9x)
        (s9x :overlap s9x3)
        (document-creation-time :before s10d)
        (s10d :overlap s10x)
        (s10x :overlap s10x3)
        (document-creation-time :before s11d)
        (s11d :overlap s11x)
        (s11x :overlap s11x8)
        (s11x :overlap s11x2)
        (s11x2 :overlap s11x3)
        (document-creation-time :before s12x)
        (s12x :overlap s12x4)
        (s12x4 :overlap s12x6)
        (s12x4 :overlap s12x10)
        (document-creation-time :before s13x2)
        (s13x2 :overlap s13x)
        (s13x :overlap s13x6)
        (document-creation-time :before s14x)
        (s14x :overlap s14x6)
        (document-creation-time :before s15x)
        (s15x :overlap s15x3)
        (s15x3 :after s15x2)
        (document-creation-time :before s16x)
        (s16x :overlap s16x6)
        (s16x6 :overlap s16x8)
        (s16x :overlap s16x2)
        (s16x2 :overlap s16x11)
        (s16x11 :overlap s16x12)
        (s16x2 :overlap s16x3)
        (s16x3 :before s16x14)
        (s16x14 :overlap s16x15)
        (document-creation-time :before s17x)
        (s17x :overlap s17x2)
        (s17x2 :overlap s17x7)
        (s17x7 :overlap s17x8)
        (s17x8 :overlap s17x11)
        (s17x7 :overlap s17x9)
        (document-creation-time :before s18x)
        (s18x :overlap s18x3)
        (s18x :overlap s18x5)
        (document-creation-time :before s19x)
        (s19x :overlap s19x2)
        (document-creation-time :before s20x)
        (s20x :overlap s20x3)
        (s20x :after s21x)
        (s21x :overlap s21x5)
        (s21x :overlap s21x2)
        (s21x2 :before s21x6)
        (s21x6 :overlap s21x10)
        (document-creation-time :before s22x)
        (s22x :overlap s22x2)
        (s22x2 :overlap s22x5)
        (s22x :overlap s22x11)
        (s22x11 :overlap s22x12)
        (document-creation-time :before s23x)
        (s23x :overlap s23x2)
        (document-creation-time :before s24x3)
        (s24x3 :overlap s24x10)
        (s24x10 :overlap s24x12)
        (document-creation-time :before s25x)
        (s25x :overlap s25x5)
        (s25x5 :overlap s25x7)
        (s25x5 :overlap s25x8)
        (s25x8 :overlap s25x18)
        (s25x5 :overlap s25x10)
        (s25x10 :overlap s25x11)
        (s25x11 :overlap s25x14)
        (s25x11 :overlap s25x17)
        (s25x11 :overlap s25x21)
        (document-creation-time :before s26x)
        (s26x :before s26x7)
        (s26x :overlap s26x13)
        (s26x7 :overlap s26x22)
        (s26x22 :overlap s26x21)
        (s26x21 :overlap s26x23)
        (s26x23 :overlap s26x18)
        (s26x18 :overlap s26x20)
        (s26x18 :overlap s26x8)
        (s26x7 :overlap s26x9)
        (s26x9 :overlap s26x10)
        (s26x10 :overlap s26x11)
        (s26x11 :overlap s26x14)
        (document-creation-time :before s27d)
        (s27d :before s27x)
        (s27x :overlap s27x3)
        (document-creation-time :before s28d)
        (s27d :overlap s28x)
        (s28x :overlap s28x4)
        (s27x4 :overlap s28x6)
        (s27x6 :overlap s28x9)
        (document-creation-time :before s29x)
        (s29x :overlap s29x2)
        (s29x2 :overlap s29x3)
        (s29x :overlap s29x7)
        (s29x7 :overlap s29x10)
        (s29x10 :overlap s29x11)
        (s29x10 :overlap s29x8)
        (document-creation-time :before s30x)
        (s30x :overlap s30x3)
        (document-creation-time :before s31x)
        (s31x :overlap s31x4)
        (s31x4 :before s31x8)
        (s31x4 :overlap s31x9)
        (s31x12 :contained s31x9)
        (s31x4 :after s31x5)
        (document-creation-time :before s32x)
        (s32x :before s32x6)
        (s32x :before s32x7)
        (s32x :before s32x8)
        (s32x :overlap s32x2)
        (s32x :overlap s32x3)
        (document-creation-time :before s33d)
        (s33d :overlap s33x)
        (document-creation-time :before s34x)
        (s34x :before s34x2)
        (s34x2 :before s34x3)
        (document-creation-time :before s34d)
        (s34d :overlap s34x3)
        (s35x3 :overlap s35x9)
        (s35x9 :overlap s35x4)
        (s35x4 :after s35x)
        (s35x :overlap s35x2)
        (s35x2 :after s35x20)
        (s35x2 :overlap s35x21)
        (document-creation-time :before s36x)
        (s36x :before s36x2)
        (s36x2 :overlap s36x3)
        (s36x3 :before s36x17)
        (s36x17 :overlap s36x18)
        (s36x3 :overlap s36x4)
        (s36x4 :before s36x7)
        (s36x7 :before s36x11)
        (s36x7 :overlap s36x16)
        (document-creation-time :before s37x)
        (s37x :before s37x3)
        (s37x3 :overlap s37x2)
        (s37x2 :overlap s37x7)
        (s37x2 :before s38x5)
        (s37x2 :overlap s39x)
        (document-creation-time :before s40x)
        (s40x :before s40x2)
        (s40x2 :before s40x37)
        (s40x37 :overlap s40x31)
        (s40x31 :overlap s40x25)
        (s40x25 :overlap s40x20)
        (s40x37 :after s40x7)
        (s40x7 :after s40x11)
        (s40x7 :overlap s40x3)
        (s40x3 :overlap s40x4)
        (s40x3 :overlap s41x)
        (s41x :overlap s41x5)
        (s41x5 :after s41x6)
        (s41x6 :overlap s40x10)
        (s41x :overlap s40x2)
        (document-creation-time :before s42x)
        (s42x :before s42x2)
        (document-creation-time :before s43x)
        (s43x :before s43x4)
        (s43x4 :contained s43x9)
        (s43x9 :overlap s43x12)
        (document-creation-time :before s44x)
        (s44x :before s44x2)
        (document-creation-time :before s44d)
        (s44d :overlap s44x3)
        (s44x3 :overlap s44x5)
        (s44x5 :overlap s44x10)
        (document-creation-time :before s45x)
        (s45x :overlap s45x7)
        (document-creation-time :before s46x)
        (s46x :overlap s46e)
        (s46x :overlap s46x14)
        (s46x14 :before s46x10)
        (document-creation-time :before s47d)
        (s47d :before s47x)
        (s47x :after s47x8)
        (document-creation-time :after s48x)
        (s48x :before s48x2)
        (s48x2 :before s48x14)
        (s48x14 :before s48x3)
        (s48x3 :overlap s48x7)
        (s48x7 :before s48x10)
        (s48x3 :overlap s48x4)
        (s48x4 :overlap s48x6)
        (document-creation-time :after s49x)
        (s49x2 :before s49x2)
        (s49x2 :overlap s49x20)
        (s49x20 :overlap s49x21)
        (s49x21 :overlap s49x3)
        (s49x3 :before s49x4)
        (s49x4 :overlap s49x6)
        (s49x6 :after s49x7)
        (s49x7 :after s49x8)
        (s49x7 :overlap s49x17)
        (document-creation-time :before s50x)
        (s50x :before s50x4)
        (s50x4 :overlap s50x5)
        (s50x5 :overlap s50x6)
        (s50x :after s50x3)
        (s50x3 :overlap s50x10)
        (document-creation-time :before s51x)
        (s51x :before s51x3)
        (s51x3 :overlap s51x4)
        (s51x4 :before s51x5)
        (s51x5 :before s51x11)
        (s51x11 :overlap s51x12)
        (s51x12 :before s51x14))
    :modal ((root :modal author)
        (author :full-affirmative s1x4)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1i2)
        (root :modal author)
        (author :full-affirmative s2x)
        (author :partial-affirmative s2x13)
        (author :full-negative s2x8)
        (root :modal author)
        (author :full-affirmative s3x6)
        (author :full-affirmative s3x)
        (root :modal author)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x6)
        (author :full-affirmative s4x2)
        (root :modal author)
        (author :full-affirmative s5x5)
        (author :full-affirmative s5x)
        (root :modal author)
        (author :full-affirmative s6x)
        (root :modal author)
        (author :full-affirmative s7x23)
        (author :full-negative s7x20)
        (author :full-affirmative s7x17)
        (author :full-affirmative s7x13)
        (author :full-affirmative s7x12)
        (author :full-affirmative s7x8)
        (author :full-affirmative s7h2)
        (author :full-affirmative s7x)
        (author :full-affirmative s7h)
        (root :modal author)
        (author :full-affirmative s8x2)
        (author :full-affirmative s8x)
        (root :modal author)
        (author :full-affirmative s9x)
        (root :modal author)
        (author :full-affirmative s10x)
        (root :modal author)
        (author :full-affirmative s11x8)
        (author :full-affirmative s11x)
        (author :full-affirmative s11x3)
        (author :full-affirmative s11x2)
        (root :modal author)
        (author :full-affirmative s12x4)
        (author :full-affirmative s12h)
        (author :full-affirmative s12x)
        (author :full-affirmative s12x6)
        (author :full-affirmative s12i3)
        (author :full-affirmative s12x10)
        (author :full-affirmative s12i2)
        (author :full-affirmative s12n)
        (s12n :full-affirmative s12h)
        (author :full-affirmative s12n)
        (s12n :full-affirmative s12x6)
        (author :full-affirmative s12n)
        (s12n :full-affirmative s12x10)
        (author :full-affirmative s12n)
        (root :modal author)
        (author :full-affirmative s13x2)
        (author :full-affirmative s13x16)
        (author :full-affirmative s13x)
        (root :modal author)
        (author :full-affirmative s14x6)
        (author :neutral-affirmative s14x)
        (root :modal author)
        (s15a :full-affirmative s15x3)
        (s15a :full-affirmative s15x2)
        (author :full-affirmative s15x)
        (author :full-affirmative s15a)
        (root :modal author)
        (author :full-affirmative s16x6)
        (author :full-affirmative s16x4)
        (s16x4 :full-affirmative s16x)
        (author :full-affirmative s16x11)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x12)
        (author :full-affirmative s16x4)
        (s16x4 :full-affirmative s16x2)
        (author :full-affirmative s16x15)
        (author :full-affirmative s16x4)
        (author :full-affirmative s16x14)
        (author :full-affirmative s16x4)
        (s16x4 :full-affirmative s16x3)
        (root :modal author)
        (author :full-affirmative s17x)
        (author :full-affirmative s17x11)
        (author :full-affirmative s17x8)
        (author :full-affirmative s17x9)
        (author :neutral-affirmative s17x7)
        (author :full-affirmative s17i2)
        (author :full-affirmative s17x2)
        (root :modal author)
        (author :full-affirmative s18x3)
        (author :full-affirmative s18x11)
        (author :full-affirmative s18x5)
        (author :full-affirmative s18x)
        (root :modal author)
        (author :full-affirmative s19x)
        (author :full-affirmative s19x2)
        (root :modal author)
        (author :full-affirmative s20x3)
        (author :full-affirmative s20i2)
        (author :full-affirmative s20x)
        (root :modal author)
        (author :full-affirmative s21x5)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x10)
        (author :full-affirmative s21x6)
        (author :full-affirmative s21x2)
        (root :modal author)
        (author :full-affirmative s22x5)
        (author :full-affirmative s22x2)
        (author :full-affirmative s22x)
        (author :full-affirmative s22x12)
        (author :full-affirmative s22x11)
        (root :modal author)
        (author :full-affirmative s23x2)
        (author :full-affirmative s23x)
        (root :modal author)
        (author :full-affirmative s24h)
        (author :full-affirmative s24x8)
        (author :full-affirmative s24x12)
        (author :full-affirmative s24x15)
        (author :full-affirmative s24x10)
        (author :full-affirmative s24x3)
        (root :modal author)
        (author :full-affirmative s25x7)
        (author :full-affirmative s25x18)
        (author :full-affirmative s25x8)
        (author :full-affirmative s25x5)
        (author :full-affirmative s25x14)
        (author :full-affirmative s25x17)
        (author :full-affirmative s25x21)
        (author :full-affirmative s25x11)
        (author :full-affirmative s25x10)
        (author :full-affirmative s25h)
        (author :full-affirmative s25x)
        (author :full-affirmative s25x29)
        (s25x29 :full-affirmative s25x5)
        (s25x5 :unspecified s25x18)
        (s25x29 :full-affirmative s25x5)
        (s25x5 :unspecified s25x8)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (s25x29 :full-affirmative s25x10)
        (s25x10 :unspecified s25x11)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (author :full-affirmative s25x29)
        (root :modal author)
        (s26x2 :full-affirmative s26x21)
        (s26x2 :full-affirmative s26x22)
        (s26x2 :full-affirmative s26x23)
        (s26x2 :full-affirmative s26x20)
        (author :full-affirmative s26x18)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x8)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x7)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x13)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x9)
        (author :full-affirmative s26x2)
        (author :full-affirmative s26x14)
        (author :full-affirmative s26x2)
        (author :partial-affirmative s26x14)
        (author :partial-affirmative s26x2)
        (author :full-affirmative s26x10)
        (author :full-affirmative s26x2)
        (root :modal author)
        (author :full-affirmative s27x3)
        (author :full-affirmative s27x)
        (root :modal author)
        (author :full-affirmative s28x8)
        (author :full-negative s28x9)
        (author :partial-affirmative s28x6)
        (author :full-affirmative s28x4)
        (author :full-affirmative s28x)
        (root :modal author)
        (author :partial-affirmative s29x3)
        (author :full-affirmative s29x)
        (author :full-affirmative s29x10)
        (author :full-affirmative s29x11)
        (author :full-affirmative s29x7)
        (author :full-affirmative s29x8)
        (root :modal author)
        (author :full-affirmative s30x3)
        (author :full-affirmative s30x)
        (root :modal author)
        (author :full-affirmative s31x8)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x12)
        (author :full-affirmative s31x2)
        (s31x2 :full-affirmative s31x9)
        (author :full-affirmative s31x4)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x5)
        (author :full-affirmative s31x2)
        (author :full-affirmative s31x)
        (author :full-affirmative s31x2)
        (root :modal author)
        (author :full-affirmative s32x6)
        (author :full-affirmative s32x7)
        (author :full-affirmative s32x8)
        (author :full-affirmative s32x)
        (author :full-affirmative s32x2)
        (author :full-affirmative s32x3)
        (root :modal author)
        (author :full-affirmative s33x)
        (root :modal author)
        (s34n :full-affirmative s34x3)
        (author :full-affirmative s34x2)
        (author :full-affirmative s34n)
        (author :full-affirmative s34x)
        (author :full-affirmative s34n)
        (root :modal author)
        (author :full-affirmative s35x9)
        (author :full-affirmative s35x4)
        (author :full-affirmative s35x)
        (author :full-affirmative s35x20)
        (author :partial-affirmative s35x21)
        (author :full-affirmative s35x2)
        (root :modal author)
        (s36n :partial-affirmative s36x3)
        (author :full-affirmative s36x11)
        (author :full-affirmative s36n)
        (author :partial-affirmative s36x8)
        (author :partial-affirmative s36n)
        (author :partial-affirmative s36x7)
        (author :partial-affirmative s36n)
        (s36n :partial-affirmative s36x4)
        (author :full-affirmative s36x2)
        (author :full-affirmative s36n)
        (author :full-affirmative s36x)
        (author :full-affirmative s36n)
        (author :full-affirmative s36x17)
        (author :full-affirmative s36x18)
        (root :modal author)
        (author :full-affirmative s37x3)
        (author :full-affirmative s37x)
        (author :full-affirmative s37x7)
        (author :full-affirmative s37x2)
        (root :modal author)
        (author :partial-affirmative s38x5)
        (author :full-affirmative s38i2)
        (root :modal author)
        (author :full-affirmative s39x)
        (root :modal author)
        (s40n :partial-affirmative s40x3)
        (s40n :partial-affirmative s40x4)
        (s40n :partial-affirmative s40x5)
        (s40n :partial-affirmative s40x6)
        (author :partial-affirmative s40x33)
        (author :partial-affirmative s40n)
        (author :partial-affirmative s40x23)
        (author :partial-affirmative s40n)
        (author :partial-affirmative s40x37)
        (author :partial-affirmative s40n)
        (author :partial-affirmative s40x24)
        (author :partial-affirmative s40n)
        (author :full-affirmative s40x2)
        (author :full-affirmative s40n)
        (author :full-affirmative s40x)
        (author :full-affirmative s40n)
        (s40n :partial-affirmative s40x37)
        (s40n :partial-affirmative s40x31)
        (s40n :partial-affirmative s40x25)
        (s40n :partial-affirmative s40x20)
        (author :partial-affirmative s40x11)
        (author :partial-affirmative s40x7)
        (author :partial-affirmative s40x4)
        (author :partial-affirmative s40x3)
        (root :modal author)
        (s41i2 :partial-affirmative s41x5)
        (author :partial-affirmative s41x10)
        (author :partial-affirmative s41i2)
        (s41i2 :partial-affirmative s41x6)
        (author :partial-affirmative s41x)
        (author :partial-affirmative s41i2)
        (author :full-negative s41x14)
        (author :full-negative s41i2)
        (author :partial-affirmative s41x2)
        (author :partial-affirmative s41i2)
        (root :modal author)
        (s42a :partial-affirmative s42x8)
        (author :partial-affirmative s42x3)
        (author :partial-affirmative s42a)
        (author :full-negative s42x4)
        (author :full-negative s42a)
        (author :neutral-affirmative s42x5)
        (author :neutral-affirmative s42a)
        (author :partial-affirmative s42x6)
        (author :partial-affirmative s42a)
        (author :full-affirmative s42x2)
        (author :full-affirmative s42a)
        (author :full-affirmative s42x)
        (author :full-affirmative s42a)
        (root :modal author)
        (s43i2 :partial-affirmative s43x4)
        (author :partial-negative s43x12)
        (author :partial-negative s43i2)
        (s43i2 :partial-affirmative s43x9)
        (author :full-affirmative s43x)
        (author :full-affirmative s43i2)
        (root :modal author)
        (s44n :partial-affirmative s44x17)
        (author :partial-affirmative s44x8)
        (author :partial-affirmative s44n)
        (author :partial-affirmative s44x3)
        (author :partial-affirmative s44n)
        (author :full-affirmative s44x2)
        (author :full-affirmative s44n)
        (author :full-affirmative s44x)
        (author :full-affirmative s44n)
        (s44n :partial-affirmative s44x10)
        (author :partial-affirmative s44x5)
        (root :modal author)
        (s45x2 :partial-affirmative s45x7)
        (author :partial-affirmative s45x)
        (author :partial-affirmative s45x2)
        (root :modal author)
        (s46x2 :partial-affirmative s46e)
        (author :partial-affirmative s46x14)
        (author :partial-affirmative s46x2)
        (author :partial-affirmative s46x10)
        (author :partial-affirmative s46x2)
        (author :partial-affirmative s46x)
        (author :partial-affirmative s46x2)
        (root :modal author)
        (s47x2 :partial-affirmative s47x8)
        (author :partial-affirmative s47x)
        (author :partial-affirmative s47x2)
        (root :modal author)
        (s48n :partial-affirmative s48x14)
        (author :partial-affirmative s48x10)
        (author :partial-affirmative s48n)
        (author :partial-affirmative s48x7)
        (author :partial-affirmative s48n)
        (s48n :partial-affirmative s48x3)
        (author :partial-affirmative s48x4)
        (author :partial-affirmative s48n)
        (author :full-affirmative s48x2)
        (author :full-affirmative s48n)
        (author :full-affirmative s48x)
        (author :full-affirmative s48n)
        (root :modal author)
        (author :full-affirmative s49x3)
        (author :full-affirmative s49a)
        (s49a :partial-affirmative s49x10)
        (author :partial-affirmative s49x20)
        (author :partial-affirmative s49a)
        (author :partial-affirmative s49x17)
        (author :partial-affirmative s49a)
        (s49a :partial-affirmative s49x12)
        (author :partial-affirmative s49x6)
        (author :partial-affirmative s49a)
        (author :partial-affirmative s49x5)
        (author :partial-affirmative s49a)
        (author :full-affirmative s49x2)
        (author :full-affirmative s49a)
        (author :full-affirmative s49x)
        (author :full-affirmative s49a)
        (author :full-affirmative s49x20)
        (s49a :partial-affirmative s49x6)
        (author :partial-affirmative s49x7)
        (author :partial-affirmative s49x8)
        (s49a :partial-affirmative s49x17)
        (author :partial-affirmative s49x4)
        (author :partial-affirmative s49x3)
        (root :modal author)
        (s50n :partial-affirmative s50x5)
        (author :partial-affirmative s50x6)
        (author :partial-affirmative s50n)
        (author :full-affirmative s50x4)
        (author :full-affirmative s50n)
        (author :full-affirmative s50x)
        (author :full-affirmative s50n)
        (author :full-affirmative s50x2)
        (author :full-affirmative s50n)
        (author :full-affirmative s50x10)
        (author :full-affirmative s50n)
        (author :full-affirmative s50x3)
        (author :full-affirmative s50n)
        (root :modal author)
        (s51a :partial-affirmative s51x5)
        (author :partial-affirmative s51x12)
        (author :partial-affirmative s51a)
        (author :partial-affirmative s51x11)
        (author :partial-affirmative s51a)
        (author :neutral-affirmative s51i2)
        (author :neutral-affirmative s51a)
        (author :full-affirmative s51x4)
        (author :full-affirmative s51a)
        (author :full-affirmative s51x3)
        (author :full-affirmative s51a)
        (author :full-affirmative s51x)
        (author :full-affirmative s51a))
    :coref ((s1n :same-entity s2x2)
        (s2x2 :same-entity s3x2)
        (s3x2 :same-entity s4n)
        (s4n :same-entity s5x2)
        (s5x2 :same-entity s6n)
        (s6n :same-entity s7n3)
        (s7n3 :same-entity s8x5)
        (s8x5 :same-entity s9n)
        (s9n :same-entity s10x4)
        (s11n2 :same-entity s11x5)
        (s11n2 :same-entity s12n)
        (s12n :same-entity s13p)
        (s12n :same-entity s16x4)
        (s16x4 :same-entity s17x4)
        (s17x4 :same-entity s18t)
        (s17x4 :same-entity s19p)
        (s17x4 :same-entity s20x8)
        (s20x6 :same-entity s21x7)
        (s17x4 :same-entity s22n2)
        (s22n2 :same-entity s23x6)
        (s23x6 :same-entity s24n2)
        (s23i2 :same-entity s25i3)
        (s24n2 :same-entity s27n2)
        (s27n2 :same-entity s28x2)
        (s28x2 :same-entity s29n2)
        (s30x2 :subset-of s29x2)
        (s30x2 :same-entity s31x2)
        (s30x4 :same-entity s31x6)
        (s30x3 :same-event s31x5)
        (s31x2 :same-entity s32x4)
        (s32x4 :same-entity s32t)
        (s32x4 :same-entity s33x2)
        (s34x3 :same-event s35x4)
        (s34g :same-entity s35g)
        (s34x6 :same-entity s35x3)
        (s34n :same-entity s36n)
        (s36n :same-entity s37n)
        (s37x10 :same-entity s38x7)
        (s38x3 :same-entity s39x8)
        (s37n :same-entity s40n)
        (s35g :same-entity s40g)
        (s40x38 :same-entity s41x7)
        (s40x2 :same-event s41i6)
        (s40n :same-entity s42n3)
        (s40n :same-entity s44n)
        (s44x17 :same-entity s45x2)
        (s44x2 :same-event s45i2)
        (s45x5 :same-entity s46x2)
        (s44x11 :same-entity s46x6)
        (s45i2 :same-event s46i2)
        (s46x6 :same-entity s47x2)
        (s46i2 :same-event s47i2)
        (s44n :same-entity s49n)))

### Differences between run 1 and the gold

Sentence 1 (《 世界 新闻 周报 》 是 一份 已经 停止 发行 的 美国 超市 小报 ， 以 报导 奇闻 轶事 、 都 会 传奇 、 恶搞 新闻 而 闻名 。)
  the gold has, you do not: 发行-01 :ARG1 小报; 停止-01 :aspect state; 发行-01 :aspect habitual; 闻名-01 :ARG1 小报; 闻名-01 :reason 报导-01; 报导-01 :ARG0 小报; and :op1 and; and :op1 奇闻; 奇闻; and :op2 轶事; 轶事
  you have, the gold does not: and :op1 identity-91; 停止-01 :ARG0 小报; 停止-01 :aspect performance; and :op2 闻名-01; 闻名-01 :ARG0 newspaper; 闻名-01 :manner 报导-01; and :op1 奇闻轶事; 奇闻轶事
Sentence 2 (该 周报 综合 了 各式各样 奇怪 的 新闻 与 专栏 ， 其中 许多 内容 都 未经 一般 的 新闻 查证 程序 。)
  the gold has, you do not: and :op1 综合-01; and; 新闻 :mod 奇怪; 奇怪; 专栏 :mod 各式各样; 专栏 :mod 奇怪; 综合-01 :aspect habitual; and :op2 经-01; 经-01; 经-01 :ARG0 内容; 内容 :mod 其中; 其中; 经-01 :ARG1 程序; identity-91 :ARG0 程序 ... (5 more)
  you have, the gold does not: 奇怪-01 :ARG0 新闻; 奇怪-01; 奇怪-01 :aspect state; and :part 内容; have-reason-91 :ARG1 综合-01; have-reason-91; have-reason-91 :ARG2 未经-01; 未经-01; 未经-01 :ARG0 内容; 未经-01 :ARG1 程序; 程序 :topic 查证-01; 未经-01 :mod 都; 未经-01 :aspect state; 综合-01 :aspect performance
Sentence 3 (该 周报 也 曾经 短暂 的 拥有 过 一个 属 自己 的 电视 节目 。)
  the gold has, you do not: 节目 :medium 电视; 属-02 :ARG0 节目; 属-02; 属-02 :ARG1 周报; 属-02 :aspect state; 拥有-01 :duration 短暂; 拥有-01 :aspect state
  you have, the gold does not: 节目 :mod 电视; 属-01 :ARG1 节目; 属-01; 属-01 :ARG0 周报; 拥有-01 :manner 短暂; 拥有-01 :aspect performance
Sentence 4 (目前 《 世界 新闻 周报 》 的 纸本 已经 停刊 ， 不过 仍 继续 发行 网络版 。)
  the gold has, you do not: newspaper :part 纸本; 停刊-01 :aspect performance; 发行-01 :aspect habitual; 继续-01 :aspect activity
  you have, the gold does not: 纸本 :possessor newspaper; 停刊-01 :aspect state; 继续-01 :aspect process
Sentence 5 (由于 其 荒诞不经 的 内容 ， 该 周报 被 称为 美国 历史 上 最富 创意 的 报纸 。)
  the gold has, you do not: have-degree-91 :ARG2 富-01; 富-01; 富-01 :ARG1 创意; 富-01 :aspect state; 报纸 :temporal 上; 历史 :place country; 称为-01 :reason 内容; 内容 :possessor 周报; 内容 :mod 荒诞不经; 荒诞不经
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 称为-01; have-degree-91 :ARG2 创意; 报纸 :place 上; 历史 :mod country; have-reason-91 :ARG2 荒诞不经-01; 荒诞不经-01; 荒诞不经-01 :ARG0 内容; 内容 :possessor thing; thing; thing :refer-person 3rd; thing :refer-number singular; 荒诞不经-01 :aspect state
Sentence 7 (创始人 格内洛索 · 波普 因为 旗下 的 八卦 小报 《 国家 询问 报 》 将 由 黑白 版面 改为 彩色 版面 ， 为 充分 运用 遗留 下来 的 黑白 )
  the gold has, you do not: have-reason-91 :ARG1 have-purpose-91; have-purpose-91; have-purpose-91 :ARG1 创立-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 人; 创始-00 :aspect performance; 创立-01 :ARG1 版面; newspaper :part 版面; 容纳-01 :ARG0 版面; 符合-01 :aspect state; 容纳-01 :aspect process; have-purpose-91 :ARG2 运用-01; 遗留-01 :aspect performance ... (11 more)
  you have, the gold does not: have-reason-91 :ARG1 consecutive; consecutive; consecutive :op1 创立-01; identity-91 :ARG1 individual-person; identity-91 :ARG2 人; 创立-01 :ARG1 newspaper; newspaper :mod 版面; 创立-01 :purpose 运用-01; 运用-01 :ARG0 individual-person; consecutive :op2 容纳-01; 容纳-01 :ARG0 newspaper; 容纳-01 :aspect performance; 改为-01 :ARG0 newspaper
Sentence 8 (黑白 印刷 也 成 了 该刊 的 特色 。)
  the gold has, you do not: 成-01; 成-01 :ARG0 印刷-01; 印刷-01; 印刷-01 :manner 黑白; 印刷-01 :aspect habitual; 成-01 :ARG1 特色; 成-01 :mod 也; 成-01 :aspect performance
  you have, the gold does not: 成为-01; 成为-01 :ARG0 印刷; 印刷; 印刷 :mod 黑白; 成为-01 :ARG1 特色; 成为-01 :mod 也; 成为-01 :aspect performance
Sentence 9 (在 1980 年代 ， 《 世界 新闻 周报 》 发行量 达到 120 万 份 。)
  the gold has, you do not: 达到-01 :ARG0 量; 量; 发行-01 :quant 量; 发行-01; 发行-01 :ARG1 newspaper; have-quant-91 :ARG1 量; have-quant-91; have-quant-91 :ARG2 1200000; have-quant-91 :unit 份
  you have, the gold does not: 达到-01 :ARG0 发行量; 发行量; 发行量 :possessor newspaper; 达到-01 :ARG1 份; 份 :quant 1200000
Sentence 10 (不过 至 2007 年 ， 该刊 发行量 已经 跌至 8 万 3 千份 。)
  the gold has, you do not: 跌-01 :ARG0 量; 量; 发行-01 :quant 量; 发行-01; 发行-01 :ARG1 刊; have-quant-91 :ARG1 量; have-quant-91; have-quant-91 :ARG2 83000; have-quant-91 :unit 份; 跌-01 :temporal date-entity
  you have, the gold does not: but-91; but-91 :ARG1 跌-01; 跌-01 :ARG0 发行量; 发行量; 发行量 :possessor 刊; 跌-01 :ARG1 份; 份 :quant 83000; 跌-01 :temporal 至; 至; 至 :op1 date-entity
Sentence 11 (2007 年 7 月 ， 母公司 美国 媒体 公司 停止 了 《 世界 新闻 周报 》 的 发行 ， 不过 周报 的 网络版 仍 继续 生存 。)
  the gold has, you do not: identity-91 :ARG1 company; identity-91; identity-91 :ARG2 公司; 公司; 公司 :mod 母; 母; 发行-01 :ARG0 company; 发行-01 :aspect process; 继续-01 :ARG0 网络版; 生存-01 :aspect state; 继续-01 :temporal date-entity; 继续-01 :aspect activity
  you have, the gold does not: have-rel-role-91 :ARG1 company; have-rel-role-91; have-rel-role-91 :ARG2 newspaper; have-rel-role-91 :ARG3 母公司; 母公司; 继续-01 :mod 仍; 仍; 继续-01 :aspect process
Sentence 12 (虽然 《 世界 新闻 周报 》 宣称 他们 的 报导 都是 真实 的 （ 他们 的 标语 ： 「 只 报导 事实 ： 世界 新闻 周报 ！ 」 ） ， 不过 大)
  the gold has, you do not: but-91 :ARG1 and; and; and :op1 宣称-01; 宣称-01 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 报导-01; 报导-01; 报导-01 :aspect habitual; have-mod-91 :ARG2 真实; 真实; have-mod-91 :mod 都; have-mod-91 :aspect state; have-mod-91 :quote 宣称-01; and :op2 identity-91 ... (20 more)
  you have, the gold does not: but-91 :ARG1 宣称-01; 宣称-01 :ARG1 真实-01; 真实-01; 真实-01 :ARG0 报导; 报导; 报导 :possessor person; person; person :refer-person 3rd; person :refer-number plural; 报导 :mod 都; 真实-01 :quote 宣称-01; 真实-01 :aspect state; but-91 :ARG2 为-02; 为-02 ... (5 more)
Sentence 13 (他们 经常 报导 的 题材 有 外星人 、 古代 航天员 、 时间 旅行 、 大脚 、 欧帕兹 等 ， 他们 甚至 创造 出 一些 在 他们 的 新闻 中 重复)
  the gold has, you do not: and :op1 报导-01; 题材 :example and; 出现-01 :ARG1 中; 新闻 :possessor person; 出现-01 :frequency 重复; 出现-01 :aspect habitual; and :op1 individual-person; individual-person; individual-person :name name; name :op1 "蝙蝠"; name :op2 "男孩"; and :op2 individual-person; individual-person; individual-person :name name ... (5 more)
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 题材; exist-91 :ARG2 and; exist-91 :aspect state; 出现-01 :place 中; 出现-01 :mod 重复; and :op1 男孩; 男孩; 男孩 :mod 蝙蝠; 蝙蝠; and :op2 外星人; 外星人; 外星人 :name name ... (3 more)
Sentence 14 (其中 最大宗 可 算是 外星人 地球 活动 。)
  the gold has, you do not: 算是-01; 算是-01 :ARG0 implicit-argument; implicit-argument; have-degree-91 :ARG1 implicit-argument; have-degree-91 :ARG1 大; 大; have-degree-91 :ARG2 最; have-degree-91 :ARG5 其中; implicit-argument :unit 宗; 宗; 算是-01 :ARG1 活动-01; 活动-01; 活动-01 :ARG0 外星人; 活动-01 :place planet ... (2 more)
  you have, the gold does not: 算-01; 算-01 :ARG1 活动; 活动; 活动 :mod 外星人; 活动 :place planet; have-degree-91 :ARG1 活动; have-degree-91 :ARG2 最大宗; 最大宗; have-degree-91 :ARG3 最; 其中 :part 活动; 算-01 :aspect state
Sentence 15 (美国 前 第一夫人 希拉里 · 克林顿 就 被 指 与 外星人 P ' Lod 有 暧昧 关系 ， 后来 还 领养 外星 宝宝 。)
  the gold has, you do not: 指-02; 指-02 :ARG1 consecutive; consecutive; consecutive :op1 有-03; 有-03; 有-03 :ARG0 and; and :op1 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91 :ARG3 第一夫人; 第一夫人; 第一夫人 :mod 前; 第一夫人 :place country; and :op2 外星人; 有-03 :ARG1 关系 ... (5 more)
  you have, the gold does not: and :op1 指-01; 指-01; 指-01 :ARG1 有-01; 有-01; 有-01 :ARG0 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 夫人; 夫人; have-degree-91 :ARG1 夫人; have-degree-91; have-degree-91 :ARG2 第一; 第一; have-degree-91 :ARG3 最 ... (16 more)
Sentence 16 (2000 年 总统大选 时 ， 该刊 报导 「 外星人 支持 布什 当 总统 」 ， 还 注销 了 双方 握手 的 合成 照片 ， 甚至 指 柯林顿 1992 )
  the gold has, you do not: 支持-01 :ARG1 当-02; 当-02; 当-02 :ARG0 individual-person; 当-02 :ARG1 总统; 报导-01 :quote 报导-01; 报导-01 :temporal event; event; event :name name; name :op1 "2000"; name :op2 "年"; name :op3 "总统大选"; and :op2 注销-00; 注销-00; 注销-00 :ARG0 刊 ... (23 more)
  you have, the gold does not: 支持-01 :ARG1 individual-person; 支持-01 :purpose 当-01; 当-01; 当-01 :ARG0 individual-person; 当-01 :ARG1 总统; 支持-01 :quote 报导-01; 报导-01 :temporal 时; 时; 时 :op1 总统大选; 总统大选; 总统大选 :temporal date-entity; date-entity :year 2000; and :op2 注销-01; 注销-01 ... (30 more)
Sentence 17 (不过 周报 内容 虽然 荒唐 ， 但 其 编辑 也 有 能力 在 标题 点 出 真实 新闻 的 荒谬 与 可笑 。)
  the gold has, you do not: 周报 :part 内容; but-91 :ARG2 有-06; 有-06; 有-06 :ARG0 编辑; 编辑 :possessor 周报; 有-06 :ARG1 能力; identity-91 :ARG1 能力; identity-91; identity-91 :ARG2 点出-01; and :op1 荒谬-01; 荒谬-01; 荒谬-01 :ARG0 新闻; 真实-01 :aspect state; 荒谬-01 :aspect state ... (7 more)
  you have, the gold does not: 内容 :possessor 周报; but-91 :ARG2 有-01; 有-01; 有-01 :ARG0 编辑; 编辑 :possessor thing; thing; thing :refer-person 3rd; thing :refer-number singular; 有-01 :ARG1 能力; 能力 :topic 点出-01; and :op1 荒谬; 荒谬; and :op2 可笑; 可笑 ... (4 more)
Sentence 18 (如 全世界 在 争论 复制人 的 道德 问题 时 ， 它 在 显著 位置 刊登 一篇 「 苏联 复制 一万个 希特勒 」 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 刊登-01; 刊登-01 :ARG1 位置; 显著-01 :aspect state; 刊登-01 :ARG2 publication; publication; publication :name name; name :op1 "「"; name :op2 "苏联"; name :op3 "复制"; name :op4 "一万个"; name :op5 "希特勒" ... (13 more)
  you have, the gold does not: 刊登-01 :ARG1 新闻; 新闻; 新闻 :quant 1; 新闻 :unit 篇; identity-91 :ARG1 新闻; identity-91; identity-91 :ARG2 复制-01; 复制-01 :ARG0 country; country; country :name name; name :op1 "苏联"; 复制-01 :ARG1 individual-person; individual-person; individual-person :name name ... (11 more)
Sentence 19 (为了 讽刺 美国 的 外交 政策 ， 他们 也 报导 了 一篇 「 美国 买通 外星人 去 追杀 宾拉登 」 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 报导-01; 报导-01 :ARG1 publication; publication; publication :name name; name :op1 "「"; name :op2 "美国"; name :op3 "买通"; name :op4 "外星人"; name :op5 "去"; name :op6 "追杀"; name :op7 "宾拉登"; name :op8 "」"; publication :unit 篇 ... (7 more)
  you have, the gold does not: 报导-01 :ARG1 新闻; 新闻; 新闻 :quant 1; 新闻 :unit 篇; identity-91 :ARG1 新闻; identity-91; identity-91 :ARG2 买通-01; 买通-01; 买通-01 :ARG0 country; 买通-01 :ARG1 外星人; 外星人; 追杀-01 :ARG0 外星人; 追杀-01; 追杀-01 :ARG1 individual-person ... (5 more)
Sentence 20 (该刊 的 一篇 新闻 「 12 位 美国 参议员 是 外星人 ！ 」 甚至 被 好事者 贴到 了 美国 参议院 记者团 的 墙上 。)
  the gold has, you do not: 好事-00 :ARG0 者; 好事-00; 好事-00 :aspect state; 贴到-01 :ARG1 墙上; 墙上; 记者团 :place 墙上; 记者团 :place building; building; building :name name; 刊 :part 新闻; identity-91 :ARG2 publication; publication; publication :name name; name :op1 "「" ... (9 more)
  you have, the gold does not: 好事-01 :ARG0 者; 好事-01; 贴到-01 :ARG1 墙; 墙; 记者团 :part 墙; government-organization :part 记者团; government-organization; government-organization :name name; 新闻 :possessor 刊; identity-91 :ARG2 identity-91; identity-91; identity-91 :ARG1 参议员; 参议员; 参议员 :quant 12 ... (10 more)
Sentence 21 (某些 记者 开玩笑 的 批评 道 ， 该 新闻 至少 少算 了 三到 四个 在 参议院 中 的 外星人 。)
  the gold has, you do not: and; and :op1 批评-01; 开玩笑-01 :ARG0 记者; 开玩笑-01 :aspect state; 批评-01 :aspect state; and :op2 道-01; 道-01; 道-01 :ARG0 记者; 道-01 :ARG1 算-02; 算-02; 算-02 :ARG0 新闻; 算-02 :ARG1 外星人; 外星人 :place government-organization; government-organization ... (13 more)
  you have, the gold does not: 批评-01 :ARG1 少算-01; 少算-01; 少算-01 :ARG0 新闻; 少算-01 :ARG1 外星人; 外星人 :quant 34; 外星人 :place 中; 中; 中 :op1 参议院; 参议院; 少算-01 :mod 至少; 少算-01 :quote 批评-01; 少算-01 :aspect performance; 批评-01 :aspect performance
Sentence 22 (在 其他 的 八卦 小报 纷纷 转向 报导 名人 隐私 与 八卦 的 同时 ， 只有 《 世界 新闻 周报 》 仍 坚持 报导 这些 为 主流 媒体 所 「 忽)
  the gold has, you do not: have-temporal-91; have-temporal-91 :ARG1 坚持-01; newspaper :mod 只有; 忽略-01 :aspect performance; 事件 :topic 新闻; 报导-01 :aspect habitual; 坚持-01 :aspect state; have-temporal-91 :ARG2 转向-01; 小报 :topic 八卦; 小报 :manner 纷纷; 转向-01 :ARG2 报导-01; 隐私 :possessor 名人; 报导-01 :aspect habitual; 转向-01 :aspect performance
  you have, the gold does not: but-91; but-91 :ARG1 转向-01; 小报 :mod 八卦; 转向-01 :ARG1 报导-01; 报导-01 :ARG0 小报; 隐私 :mod 名人; 转向-01 :manner 纷纷; 转向-01 :aspect process; but-91 :ARG2 坚持-01; 报导-01 :ARG0 newspaper; 事件 :mod 新闻; 事件 :mod 这些; 这些; 坚持-01 :mod 只有 ... (3 more)
Sentence 23 (据 其中 数百篇 该刊 新闻 的 作者 马克 · 米勒 所言 ， 这些 新闻 100% 是 虚构 的 。)
  the gold has, you do not: 言-02; 言-02 :ARG0 individual-person; implicit-predicate :ARG0 individual-person; implicit-predicate; implicit-predicate :ARG1 新闻; 刊 :part 新闻; 新闻 :quant 数; 数; 数 :op1 100; 新闻 :unit 篇; 篇; 新闻 :mod 其中; 其中; 言-02 :ARG1 虚构-01 ... (5 more)
  you have, the gold does not: 新闻 :quant 100%; 100%; 虚构-01 :source 作者; 作者; identity-91 :ARG1 作者; identity-91; identity-91 :ARG2 individual-person; 写-01 :ARG0 作者; 写-01; 写-01 :ARG1 新闻; 新闻 :quant 数百篇; 数百篇; 新闻 :possessor 刊; 言-01 :ARG0 作者 ... (1 more)
Sentence 24 (不过 内容 虽然 荒诞不经 ， 世界 新闻 周报 的 新闻 内容 仍然 严格 遵循 新闻 报导 格式 ， 有 报导 日期 、 新闻 来源 、 专家 说法 等等 )
  the gold has, you do not: but-91 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 内容; have-mod-91 :ARG2 荒诞不经; 荒诞不经; have-mod-91 :aspect state; 新闻 :part 内容; newspaper :part 新闻; 报导-01 :manner 格式; 报导-01; 报导-01 :ARG1 新闻; 报导-01 :aspect process; 有-03 :ARG0 格式; 有-03 ... (15 more)
  you have, the gold does not: but-91 :ARG1 荒诞不经-01; 荒诞不经-01; 荒诞不经-01 :ARG0 内容; 荒诞不经-01 :aspect state; 内容 :mod 新闻; 内容 :possessor newspaper; 格式 :mod 报导; 报导; 格式 :mod 新闻; 遵循-01 :mod 仍然; 仍然; 有-01 :ARG0 遵循-01; 有-01; 有-01 :ARG1 and ... (8 more)
Sentence 25 (该刊 编辑 告诉 米勒 ， 他 写 的 新闻 表面 上 必须 「 看起来 有 这么 一回事 」 ， 因为 他们 必须 同时 满足 一半 认真 的 读者 ， 与 )
  the gold has, you do not: have-org-role-91 :ARG3 编辑; have-org-role-91; have-org-role-91 :ARG2 刊; 告诉-01 :ARG1 have-reason-91; 写-01 :aspect habitual; 必须-01 :ARG1 看-05; 看-05; 看-05 :ARG0 有-04; 有-04; 有-04 :ARG1 事; 事; 事 :mod 这么; 这么; 事 :unit 回 ... (38 more)
  you have, the gold does not: 编辑 :mod 刊; 告诉-01 :ARG1 必须-01; 必须-01 :ARG1 看起来-01; 看起来-01; 看起来-01 :ARG1 有-01; 有-01; 有-01 :ARG1 一回事; 一回事; 必须-01 :manner 表面; 表面; have-reason-91 :ARG2 满足-01; 满足-01 :ARG0 person; person; person :refer-person 3rd ... (16 more)
Sentence 26 (一位 编辑 受访 时 曾 回忆 他 写过 的 一个 「 新闻 」 ： 「 一个人 节食 到 太 饿 了 ， 以致于 拿着 斧头 追着 侏儒 跑 ， 因为 他 把)
  the gold has, you do not: and; and :op1 回忆-01; have-reason-91 :ARG1 have-reason-91; have-reason-91; 追-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 追-01 :aspect endeavor; 追-01 :manner 拿-03; 拿-03; 拿-03 :ARG0 individual-person; 拿-03 :ARG1 斧头; 拿-03 :aspect performance ... (50 more)
  you have, the gold does not: 写-01 :ARG1 新闻; 追-01 :ARG0 人; 人; 人 :quant 1; 节食-01 :ARG0 人; 追-01 :instrument 斧头; 追-01 :quote 回忆-01; 看成-01 :ARG0 人; 回忆-01 :concession 虚构-01; 回忆-01 :temporal 时; 时; 时 :op1 受访-01; 回忆-01 :mod 曾
Sentence 27 (在 2004 年 以前 ， 《 世界 新闻 周报 》 从不 公开 怀疑 自己 报导 的 真实性 。)
  the gold has, you do not: 报导-01 :aspect habitual; 怀疑-01 :temporal 从; 从; 怀疑-01 :aspect state
  you have, the gold does not: 怀疑-01 :polarity -; 怀疑-01 :aspect habitual
Sentence 28 (不过 2004 年 开始 ， 该刊 开始 加注 警语 ： 「 为了 娱乐 起见 ， 请 读者 暂时 抛开 自己 的 不信任 」 。)
  the gold has, you do not: 开始-01 :ARG1 加注-00; 加注-00; 加注-00 :ARG1 警语; 抛开-01 :ARG1 identity-91; 抛开-01 :ARG0 者; 者; 读-01 :ARG0 者; 读-01; 抛开-01 :ARG1 信任-01; 信任-01; 信任-01 :ARG0 者; 信任-01 :polarity -; 信任-01 :aspect process; 抛开-01 :reason 娱乐 ... (8 more)
  you have, the gold does not: but-91; but-91 :ARG1 开始-01; 开始-01 :ARG1 加注-01; 加注-01; 加注-01 :ARG0 刊; 加注-01 :ARG1 警语; identity-91 :ARG2 抛开-01; 抛开-01 :ARG0 读者; 读者; 抛开-01 :ARG1 不信任; 不信任; 不信任 :possessor 读者; 抛开-01 :purpose 娱乐-01; 娱乐-01 ... (2 more)
Sentence 29 (由于 《 世界 新闻 周报 》 的 新闻 「 看起来 有 这么 一回事 」 ， 有时 会 导致 了 不明就里 的 中文 媒体 引用 报导 ， 成为 网络 谣言 )
  the gold has, you do not: have-reason-91 :ARG1 consecutive; consecutive; consecutive :op1 导致-01; 导致-01 :ARG1 and; and; and :op1 引用-01; 媒体 :medium 中文; 引用-01 :ARG1 新闻; 引用-01 :mod 不明就里; 不明就里; 引用-01 :aspect performance; and :op2 报导-01; 报导-01; 报导-01 :ARG0 媒体 ... (31 more)
  you have, the gold does not: have-reason-91 :ARG1 导致-01; 导致-01 :ARG0 新闻; 新闻 :possessor newspaper; 导致-01 :ARG1 引用-01; 媒体 :mod 中文; 不明就里-01 :ARG0 媒体; 不明就里-01; 引用-01 :ARG1 报导; 报导; 成为-01 :ARG0 引用-01; 谣言 :mod 网络; 谣言 :topic 报导; 报导; 报导 :mod 假 ... (10 more)
Sentence 30 (其中 最 著名 的 就是 「 木乃伊 怀孕 」 的 新闻 。)
  the gold has, you do not: 著名-01; 著名-01 :ARG0 新闻; identity-91 :ARG2 怀孕-01; 怀孕-01 :aspect process; 著名-01 :mod 其中; have-degree-91 :ARG2 著名-01; 著名-01 :aspect state
  you have, the gold does not: have-degree-91 :ARG1 新闻; have-degree-91 :ARG2 著名; 著名; 其中 :part 新闻; identity-91 :ARG2 新闻; 新闻; 新闻 :topic 怀孕-01; identity-91 :aspect state
Sentence 31 (该 新闻 表示 一个 出土 的 木乃伊 响应 了 博物馆 看守人 「 爱 的 呼唤 」 ， 甚至 怀 了 看守人 的 孩子 。)
  the gold has, you do not: 表示-01 :ARG1 consecutive; consecutive; consecutive :op1 响应-01; 出土-01 :aspect performance; 响应-01 :ARG1 呼唤-01; 呼唤-01; 呼唤-01 :topic 爱; 呼唤-01 :possessor 人; 人; 看守-01 :ARG0 人; 看守-01; 看守-01 :ARG1 博物馆; 看守-01 :aspect habitual; 呼唤-01 :aspect performance ... (10 more)
  you have, the gold does not: 表示-01 :ARG1 and; and; and :op1 响应-01; 响应-01 :ARG1 呼唤; 呼唤; 呼唤 :mod 爱; 呼唤 :possessor 看守人; 看守人; 看守人 :mod 博物馆; and :op2 怀-01; 怀-01; 怀-01 :ARG0 木乃伊; 怀-01 :ARG1 孩子; 孩子 :possessor 看守人 ... (2 more)
Sentence 32 (此 新闻 历经 了 香港 《 文汇报 》 与 中国 新浪网 的 报导 与 大量 信件 转寄 ， 流传 甚广 ， 被 评为 「 2002 年 十大 假 新闻 」 )
  the gold has, you do not: 报导-01 :ARG0 newspaper; newspaper :place city; city; city :name name; 报导-01 :aspect performance; and :op2 报导-01; 报导-01; 报导-01 :ARG0 newspaper; newspaper; newspaper :name name; newspaper :place country; 报导-01 :aspect performance; and :op3 转寄-00; 转寄-00 :aspect performance ... (12 more)
  you have, the gold does not: 报导-01 :ARG0 and; and; and :op1 newspaper; newspaper :place country-region; country-region; country-region :name name; and :op2 company; company; company :name name; company :place country; and :op2 转寄-00; 流传-01 :manner 甚广; 甚广; 流传-01 :aspect process ... (6 more)
Sentence 33 (该 新闻 直到 2012 年 仍 为 凤凰网 所 引用 。)
  the gold has, you do not: 引用-01 :ARG0 newspaper; newspaper; newspaper :name name; 引用-01 :aspect performance
  you have, the gold does not: 引用-01 :ARG0 company; company; company :name name; 引用-01 :aspect state
Sentence 34 (《 大纪元 时报 》 引用 报导 ， NASA 早 在 1993 年 就 拍 到 一张 「 宇宙 天国 」 的 照片 。)
  the gold has, you do not: consecutive; consecutive :op1 引用-01; 引用-01 :ARG1 implicit-argument; implicit-argument; consecutive :op2 报导-01; 报导-01 :ARG0 newspaper; 报导-01 :ARG1 拍-01; 拍-01; 拍-01 :ARG0 government-organization; 拍-01 :ARG1 天国; 天国 :place 宇宙; 拍-01 :ARG2 照片; 拍-01 :temporal date-entity; 拍-01 :aspect performance ... (2 more)
  you have, the gold does not: 引用-01 :ARG1 报导-01; 报导-01 :ARG1 拍到-01; 拍到-01; 拍到-01 :ARG0 government-organization; 拍到-01 :ARG1 照片; 照片 :topic 天国; 天国 :mod 宇宙; 拍到-01 :temporal date-entity; 拍到-01 :mod 就; 就; 拍到-01 :quote 引用-01; 拍到-01 :aspect performance
Sentence 35 (据传 这张 黑暗 中 散发 璀璨 光芒 的 天国 城市 照 ， 是 16 年前 NASA 通过 哈伯 望远镜 所 摄得 ， 不但 引起 美国 前 总统 柯林顿 )
  the gold has, you do not: and :op1 摄-00; 摄-00; 摄-00 :ARG0 government-organization; 摄-00 :ARG2 照; 照 :unit 张; 张; 照 :mod 这; 这; 照 :topic 城市; 散发-01 :ARG0 城市; 散发-01 :aspect state; 散发-01 :place 黑暗中; 黑暗中; 摄-00 :instrument product ... (23 more)
  you have, the gold does not: 据传-01; 据传-01 :ARG1 and; and :op1 摄得-01; 摄得-01; 摄得-01 :ARG0 government-organization; 摄得-01 :ARG1 照; 照 :mod 城市; 照 :mod 这张; 这张; 散发-01 :ARG0 照; 散发-01 :place 中; 中; 中 :op1 黑暗; 黑暗 ... (22 more)
Sentence 36 (《 大纪元 时报 》 引用 报导 ， 1995 年 一位 美国 天文 学家 克芬德 · 路丁 博士 公布 了 他 的 惊人 发现 ， 声称 他 在 观察 火星 )
  the gold has, you do not: and; and :op1 引用-01; 引用-01 :ARG1 implicit-argument; implicit-argument; and :ARG1 报导-01; 报导-01; 报导-01 :ARG0 newspaper; 报导-01 :ARG1 and; and; and :op1 公布-01; identity-91 :ARG2 天文学家; 天文学家; 天文学家 :place country; 天文学家 :quant 1 ... (64 more)
  you have, the gold does not: 引用-01 :ARG1 报导; 报导; identity-91 :ARG1 报导; identity-91 :ARG2 公布-01; identity-91; identity-91 :ARG2 学家; 学家; 学家 :mod 天文; 天文; 学家 :quant 1; 学家 :unit 位; 学家 :place country; 公布-01 :ARG1 发现; 发现 ... (4 more)
Sentence 37 (《 大纪元 时报 》 引用 报导 ， 以 大篇幅 刊载 了 一张 在 巴格达 上空 的 照片 ， 照片 酷似 撒旦魔 狰狞 的 脸庞 。)
  the gold has, you do not: and; and :op1 and; and; and :op1 引用-01; and :op2 报导-01; 报导-01 :ARG0 newspaper; 报导-01 :aspect performance; and :op2 刊载-01; newspaper; 撒旦魔 :part 脸庞; 酷似-01 :aspect state; 照片 :topic 上空; city :part 上空
  you have, the gold does not: 引用-01 :ARG1 报导-01; 报导-01 :ARG1 刊载-01; 照片 :place 上空; 上空 :op1 city; 脸庞 :possessor 撒旦魔
Sentence 38 (该文 的 大 标题 为 撒旦魔 的 脸庞 出现 在 伊拉克 。)
  the gold has, you do not: identity-91; identity-91 :ARG1 标题; 文 :part 标题; 文; 文 :mod 该; 该; identity-91 :ARG2 出现-01; 出现-01 :ARG0 country; 出现-01 :ARG1 脸庞; 脸庞 :part 撒旦魔; 出现-01 :aspect state; identity-91 :aspect state
  you have, the gold does not: 为-02; 为-02 :ARG0 标题; 标题 :possessor 该文; 该文; 为-02 :ARG1 出现-01; 出现-01 :ARG0 脸庞; 脸庞 :possessor 撒旦魔; 出现-01 :place country; 为-02 :aspect state
Sentence 39 (该文 右下角 特意 同时 刊登 伊拉克 前 总统 萨达姆 的 照片 。)
  the gold has, you do not: 刊登-01 :ARG1 右下角; 右下角 :part 文; 文; 文 :mod 该; 该; 刊登-01 :ARG2 照片; 照片 :topic individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 country; have-org-role-91 :ARG3 总统
  you have, the gold does not: 刊登-01 :ARG0 该文; 该文; 刊登-01 :ARG1 照片; 照片 :possessor individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 总统; 总统 :place country; 刊登-01 :place 右下角; 该文 :part 右下角
Sentence 40: your graph is missing or cannot be read.
Sentence 41 (尽管 当局 认为 照片 不具 任何 意义 ， 前 美国 总统 柯林顿 仍 要求 把 照片 复制 给 葛培理 牧师 、 教宗 若望 保禄 二世 等 具 影响力 的)
  the gold has, you do not: but-91; but-91 :ARG1 要求-03; 要求-03; 要求-03 :ARG0 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 country; have-org-role-91 :ARG3 总统; 要求-03 :ARG1 consecutive; consecutive; consecutive :op1 复制-01; 复制-01 :aspect performance; 复制-01 :quote implicit-predicate; consecutive :op2 给-01 ... (17 more)
  you have, the gold does not: 要求-02; 要求-02 :ARG0 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 总统; 总统 :place country; 要求-02 :ARG1 人物; 要求-02 :ARG2 复制-01; 要求-02 :concession 认为-02; 认为-02; 认为-02 :ARG0 当局; 认为-02 :ARG1 具-01; 意义 :quant 任何; 具-01 :quote 认为-02 ... (3 more)
Sentence 42 (《 人民报 》 、 《 大纪元 时报 》 、 新唐人 电视 引用 报导 ， 在 拿破仑 头骨 上 发现 被 外星人 植入 的 芯片 ， 该 芯片 的 制造 技术)
  the gold has, you do not: name :op1 "人民报"; name :op1 "大纪元"; name :op2 "时报"; and :op3 newspaper; newspaper; newspaper :name name; 报导-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 引起-01; have-reason-91 :ARG2 and; and :op1 发现-01; 植入-00 :aspect performance; 发现-01 :place 上; 头骨 :part individual-person ... (15 more)
  you have, the gold does not: and :op1 引用-01; name :op1 "《"; name :op2 "人民报"; name :op3 "》"; name :op1 "《"; name :op2 "大纪元"; name :op3 "时报"; name :op4 "》"; and :op3 company; company; company :name name; 报导-01 :ARG1 发现-01; 芯片 :place 上; individual-person :part 头骨 ... (22 more)
Sentence 43 (俄罗斯 应用 飞碟学 学会 会长 、 俄罗斯 科学院 院士 弗拉季米尔 ． 阿扎扎 称 ， 法国 科学家 曾 对 拿破仑 的 遗骸 进行 过 秘密 检查 ， 结)
  the gold has, you do not: 称-02; 称-02 :ARG0 individual-person; name :op2 "应用"; name :op3 "飞碟学"; name :op4 "学会"; have-org-role-91 :ARG2 academic-organization; academic-organization; academic-organization :name name; 称-02 :ARG1 consecutive; consecutive :op1 检查-01; 检查-01 :ARG0 科学家; 检查-01 :temporal 曾; 检查-01 :aspect performance; 检查-01 :quote 称-02 ... (12 more)
  you have, the gold does not: 称-01; 称-01 :ARG0 individual-person; have-org-role-91 :ARG2 学会; 学会; 学会 :mod 飞碟学; 飞碟学; 学会 :mod 应用; 应用; 学会 :place country; 称-01 :ARG1 consecutive; consecutive :op1 进行-01; 进行-01; 进行-01 :ARG0 科学家; country ... (8 more)
Sentence 44 (《 大纪元 时报 》 引用 报导 ， 1987 年 ， 前 苏联 科学家 公布 了 一条 十分 惊人 的 消息 ， 在 月球 背向 地球 一面 的 火山口 中 )
  the gold has, you do not: 科学家 :place country-region; country-region; country-region :name name; name :op1 "前"; name :op2 "苏联"; 轰炸机 :temporal date-entity; date-entity :era 二战时期; 二战时期; 停放-01 :ARG2 中; 中 :op1 口; 口; 口 :part 火山; 火山; 火山 :place 一面 ... (21 more)
  you have, the gold does not: 科学家 :mod 前; 前; 科学家 :place country; name :op1 "苏联"; 消息 :mod 惊人; country; country :name name; 轰炸机 :temporal 时期; 时期; 时期 :mod 二战; 二战; 停放-01 :place 中; 中 :op1 火山口; 火山口 ... (4 more)
Sentence 45 (这个 消息 是 前 苏联 科学家 从 人造 卫星 发回 的 一组 照片 得知 的 。)
  the gold has, you do not: 科学家 :place country-region; country-region; country-region :name name; name :op1 "前"; name :op2 "苏联"; 得知-01 :ARG2 照片; 发回-01 :ARG3 卫星; 人造-01 :ARG0 卫星; 人造-01; 人造-01 :aspect state; 发回-01 :aspect performance; 发回-01 :quote implicit-predicate; 得知-01 :quote implicit-predicate; implicit-predicate
  you have, the gold does not: 科学家 :mod 前; 前; 科学家 :place country; country; country :name name; name :op1 "苏联"; 得知-01 :source 照片; 发回-01 :ARG2 卫星; 卫星 :mod 人造; 人造
Sentence 46 (据 照片 显示 ， 这 架飞机 的 机身 和 机翼 上 有 明显 的 美国 空军 标志 ， 飞机 的 有些 地方 已 被 陨石 破坏 ， 但 机体 依然 完好 )
  the gold has, you do not: 显示-01 :ARG1 and; exist-91 :ARG0 and; and :op1 上; 上; 上 :op1 机身; 飞机 :part 机身; 飞机 :mod 这; 飞机 :unit 架; 架; and :op2 上; 上; 上 :op1 机翼; 飞机 :part 机翼; exist-91 :ARG1 标志 ... (13 more)
  you have, the gold does not: but-91 :ARG1 and; exist-91 :ARG1 and; and :op1 机身; and :op2 机翼; 架飞机 :part and; 架飞机; 架飞机 :mod 这; exist-91 :ARG2 标志; 标志 :mod 明显; 明显; 标志 :mod 空军; 空军; 空军 :place country; country ... (6 more)
Sentence 47 (然而 ， 1988 年 7 月 ， 这架 飞机 竟然 从 月球山 神秘 地 消失 了 ， 令 科学家 们 大惑不解 。)
  the gold has, you do not: 飞机 :mod 这; 这; 飞机 :unit 机; 机; 消失-01 :place 山; 山; 山 :place planet; planet; planet :name name; name; name :op1 "月球"; 消失-01 :mod 竟然; 竟然; 大惑不解-01 :cause 消失-01 ... (4 more)
  you have, the gold does not: 飞机 :mod 这架; 这架; 消失-01 :source 月球山; 月球山; 令-01 :cause 消失-01; 令-01; 令-01 :ARG1 科学家; 令-01 :ARG2 大惑不解-01; 令-01 :aspect performance
Sentence 48 (环球网 引用 报导 ， 约瑟夫 · 肯尼迪 在 20 世纪 30 年代 曾任 驻 英国 大使 时 ， 曾 拒绝 为 500 名 被 送 进 纳粹 死亡 集中营 )
  the gold has, you do not: 引用-01 :ARG0 newspaper; newspaper; newspaper :name name; have-reason-91 :ARG1 诅咒-01; 诅咒-01; 诅咒-01 :ARG0 人; 诅咒-01 :ARG1 individual-person; 诅咒-01 :quote 报导-01; 诅咒-01 :aspect performance; have-reason-91 :ARG2 拒绝-01; 送进-01 :ARG1 人; 送进-01; 送进-01 :ARG1 集中营; 集中营 :mod political-party ... (21 more)
  you have, the gold does not: 引用-01 :ARG0 company; company; company :name name; have-reason-91 :ARG1 拒绝-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 country; have-org-role-91 :ARG3 大使; 派发-01 :ARG0 individual-person; 送-01 :ARG1 人; 送-01; 送-01 :ARG2 集中营; 集中营 :mod 纳粹; 纳粹 ... (17 more)
Sentence 49 (《 大纪元 时报 》 、 《 自由 时报 》 引用 报导 ， 据 美国 世界 新闻 周报 报导 ， 传 恐怖 首脑 宾拉登 下令 八千名 身染 艾滋 的 美女 )
  the gold has, you do not: 报导-01 :ARG1 and; and :op1 据-02; 据-02; 据-02 :ARG1 报导-01; 报导-01; 据-02 :aspect state; and :op2 传-01; 传-01; 传-01 :ARG1 下令-01; 首脑 :mod 恐怖-01; 恐怖-01; 大兵 :place country; 勾引-01 :quote 报导-01; 勾引-01 :aspect process ... (26 more)
  you have, the gold does not: 报导-01 :ARG1 下令-01; 首脑 :mod 恐怖; 恐怖; 身染-01 :ARG0 美女; 身染-01; 身染-01 :ARG1 艾滋; 艾滋; 大兵 :mod country; 勾引-01 :place and; and :op1 夜总会; and :op2 酒吧; 勾引-01 :manner 专门; 勾引-01 :purpose and; and ... (9 more)
Sentence 50 (《 时代 商报 》 引用 报导 ， 美国 总统 布什 因为 美国 国债 数字 庞大 ， 要 把 夏威夷 卖 给 日本 还债 ， 新闻 并 置于 该报 的 头版 )
  the gold has, you do not: and :op1 引用-01; 报导-01 :ARG1 have-reason-91; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 country; have-org-role-91 :ARG3 总统; 卖-01 :ARG1 state; state; state :name name; 卖-01 :quote 报导-01; 卖-01 :aspect process; 还债-01 :quote 报导-01; 还债-01 :aspect process; 数字 :topic 国债 ... (20 more)
  you have, the gold does not: 报导-01 :ARG1 and; and :op1 have-reason-91; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 总统; 总统 :place country; 卖-01 :ARG1 island; island; island :name name; 还债-01 :ARG0 individual-person; 卖-01 :quote 引用-01; 数字 :mod 国债; 庞大-01 :quote 引用-01; and :op2 置于-01 ... (15 more)
Sentence 51 (新华网 、 《 东森 新闻 报 》 、 中央 电视台 网站 等 引用 报导 ， 形容 了 美国 白宫 安全 官员 开除 了 一 年轻 女 实习生 ， 因为 她 )
  the gold has, you do not: and :op1 newspaper; newspaper; newspaper :name name; and :op3 newspaper; newspaper; newspaper :name name; name :op3 "网站"; 形容-01 :ARG0 报导-01; 官员 :place building; name :op1 "白宫"; building :place country; country; country :name name; 开除-01 :aspect performance ... (23 more)
  you have, the gold does not: and :op1 company; company; company :name name; and :op3 网站; 网站; 网站 :possessor company; company; company :name name; 报导-01 :ARG1 形容-01; 形容-01 :ARG0 and; building :part 官员; name :op2 "白宫"; 开除-01 :quote 形容-01; and :op1 引诱-01 ... (16 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发行-01(s1)); (发行-01(s1) :overlap 停止-01(s1)); (闻名-01(s1) :contained 发行-01(s1)); (发行-01(s1) :overlap 报导-01(s1)); (author :full-affirmative 发行-01(s1)); (author :full-affirmative 报导-01(s1)); (document-creation-time :before 综合-01(s2)); (综合-01(s2) :overlap 经-01(s2)); (经-01(s2) :overlap 查证-01(s2)); (author :partial-affirmative 查证-01(s2)); (author :full-negative 经-01(s2)); (拥有-01(s3) :overlap 属-02(s3)); (author :full-affirmative 属-02(s3)); (document-creation-time :depends-on 停刊-01(s4)); (停刊-01(s4) :overlap 继续-01(s4)); (继续-01(s4) :overlap 发行-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :depends-on 称为-01(s5)); (称为-01(s5) :overlap 富-01(s5)); (author :full-affirmative 富-01(s5)); (document-creation-time :before date-entity(s6)); (date-entity(s6) :overlap 创刊-01(s6)); (document-creation-time :before 创立-01(s7)); (创立-01(s7) :overlap 创始-00(s7)); (创立-01(s7) :overlap 容纳-01(s7)); (容纳-01(s7) :overlap 符合-01(s7)); (创立-01(s7) :overlap 运用-01(s7)); (运用-01(s7) :before 遗留-01(s7)) ... (535 more)
  you have, the gold does not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 停止-01(s1)); (document-creation-time :overlap 停刊-01(s4)); (document-creation-time :before 创刊-01(s6)); (创刊-01(s6) :after 创立-01(s7)); (创立-01(s7) :after 容纳-01(s7)); (author :full-affirmative 成为-01(s8)); (容纳-01(s7) :after 达到-01(s9)); (达到-01(s9) :after 跌-01(s10)); (跌-01(s10) :after 停止-01(s11)); (刊(s10) :same-entity newspaper(s11)); (宣称-01(s12) :full-affirmative 真实-01(s12)); (author :full-affirmative 为-02(s12)); (author :full-affirmative exist-91(s13)); (author :full-affirmative 算-01(s14)); (document-creation-time :before 指-01(s15)); (指-01(s15) :overlap 领养-00(s15)); (author :full-affirmative 指-01(s15)); (author :full-affirmative 领养-00(s15)); (author :full-affirmative 报导-01(s16)); (author :full-affirmative 注销-01(s16)); (author :full-affirmative 指-01(s16)); (author :full-affirmative 有-01(s17)); (刊(s16) :same-entity 刊(s20)); (document-creation-time :before 批评-01(s21)); (批评-01(s21) :full-affirmative 少算-01(s21)); (document-creation-time :overlap 坚持-01(s22)); (刊(s20) :same-entity newspaper(s22)) ... (45 more)

### Differences between run 2 and the gold

Sentence 1 (《 世界 新闻 周报 》 是 一份 已经 停止 发行 的 美国 超市 小报 ， 以 报导 奇闻 轶事 、 都 会 传奇 、 恶搞 新闻 而 闻名 。)
  the gold has, you do not: 发行-01 :ARG1 小报; 停止-01 :aspect state; 发行-01 :aspect habitual; 闻名-01 :ARG1 小报; 闻名-01 :reason 报导-01; 报导-01 :ARG0 小报; and :op1 and; and :op1 奇闻; and :op2 轶事
  you have, the gold does not: and :op1 identity-91; 停止-01 :ARG0 小报; 发行-01 :ARG1 newspaper; 发行-01 :aspect process; 停止-01 :aspect performance; and :op2 闻名-01; 闻名-01 :ARG0 newspaper; 闻名-01 :manner 报导-01; 报导-01 :ARG0 newspaper; and :op1 轶事; 轶事 :mod 奇闻
Sentence 2 (该 周报 综合 了 各式各样 奇怪 的 新闻 与 专栏 ， 其中 许多 内容 都 未经 一般 的 新闻 查证 程序 。)
  the gold has, you do not: 新闻 :mod 奇怪; 奇怪; 专栏 :mod 各式各样; 专栏 :mod 奇怪; 综合-01 :aspect habitual; 内容 :mod 其中; 其中; identity-91 :ARG0 程序; identity-91; identity-91 :ARG1 查证-01; 查证-01 :ARG1 新闻; 经-01 :aspect process
  you have, the gold does not: 奇怪-01 :ARG0 新闻; 奇怪-01; 奇怪-01 :aspect state; and :part 内容; 综合-01 :aspect performance; 经-01 :polarity -; 程序 :topic 新闻; 查证-01 :ARG0 新闻; 经-01 :aspect state
Sentence 3 (该 周报 也 曾经 短暂 的 拥有 过 一个 属 自己 的 电视 节目 。)
  the gold has, you do not: 节目 :medium 电视; 属-02 :ARG0 节目; 属-02; 属-02 :ARG1 周报; 属-02 :aspect state; 拥有-01 :duration 短暂
  you have, the gold does not: 节目 :mod 电视; 节目 :possessor 周报; 拥有-01 :manner 短暂
Sentence 4 (目前 《 世界 新闻 周报 》 的 纸本 已经 停刊 ， 不过 仍 继续 发行 网络版 。)
  the gold has, you do not: 停刊-01 :aspect performance; 发行-01 :aspect habitual; 继续-01 :aspect activity
  you have, the gold does not: 停刊-01 :aspect state; newspaper :part 网络版; 发行-01 :aspect process; 继续-01 :aspect process
Sentence 5 (由于 其 荒诞不经 的 内容 ， 该 周报 被 称为 美国 历史 上 最富 创意 的 报纸 。)
  the gold has, you do not: have-degree-91 :ARG2 富-01; 富-01; 富-01 :ARG1 创意; 富-01 :aspect state; 报纸 :temporal 上; 历史 :place country; 称为-01 :reason 内容; 内容 :possessor 周报; 内容 :mod 荒诞不经; 荒诞不经; 称为-01 :aspect performance
  you have, the gold does not: have-reason-91; have-reason-91 :ARG1 称为-01; have-degree-91 :ARG2 创意; 报纸 :place 上; 历史 :mod country; 称为-01 :aspect state; have-reason-91 :ARG2 内容; 内容 :possessor thing; thing; thing :refer-person 3rd; thing :refer-number singular; 荒诞不经-01 :ARG0 内容; 荒诞不经-01; 荒诞不经-01 :aspect state
Sentence 7 (创始人 格内洛索 · 波普 因为 旗下 的 八卦 小报 《 国家 询问 报 》 将 由 黑白 版面 改为 彩色 版面 ， 为 充分 运用 遗留 下来 的 黑白 )
  the gold has, you do not: have-reason-91 :ARG1 have-purpose-91; have-purpose-91; have-purpose-91 :ARG1 创立-01; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG3 人; 创立-01 :ARG1 版面; newspaper :part 版面; 容纳-01 :ARG0 版面; 容纳-01 :aspect process; have-purpose-91 :ARG2 运用-01; 运用-01 :aspect activity; have-purpose-91 :aspect state; 改为-01 :ARG1 版面 ... (9 more)
  you have, the gold does not: have-reason-91 :ARG1 and; and; and :op1 创立-01; identity-91 :ARG1 individual-person; identity-91 :ARG2 人; 创立-01 :ARG1 newspaper; newspaper :mod 版面; 创立-01 :purpose 运用-01; 运用-01 :ARG0 individual-person; 运用-01 :aspect process; 创立-01 :temporal 于是; 于是; and :op2 容纳-01; 容纳-01 :ARG0 newspaper ... (3 more)
Sentence 8 (黑白 印刷 也 成 了 该刊 的 特色 。)
  the gold has, you do not: 成-01; 成-01 :ARG0 印刷-01; 印刷-01 :manner 黑白; 印刷-01 :aspect habitual; 成-01 :ARG1 特色; 成-01 :mod 也; 成-01 :aspect performance
  you have, the gold does not: 成为-01; 成为-01 :ARG0 印刷-01; 印刷-01 :mod 黑白; 印刷-01 :aspect process; 成为-01 :ARG1 特色; 成为-01 :mod 也; 成为-01 :aspect performance
Sentence 9 (在 1980 年代 ， 《 世界 新闻 周报 》 发行量 达到 120 万 份 。)
  the gold has, you do not: 达到-01 :ARG0 量; 量; 发行-01 :quant 量; 发行-01; 发行-01 :ARG1 newspaper; have-quant-91 :ARG1 量; have-quant-91; have-quant-91 :ARG2 1200000; have-quant-91 :unit 份
  you have, the gold does not: 达到-01 :ARG0 发行量; 发行量; 发行量 :possessor newspaper; 达到-01 :ARG1 份; 份 :quant 1200000
Sentence 10 (不过 至 2007 年 ， 该刊 发行量 已经 跌至 8 万 3 千份 。)
  the gold has, you do not: 跌-01 :ARG0 量; 量; 发行-01 :quant 量; 发行-01; 发行-01 :ARG1 刊; have-quant-91 :ARG1 量; have-quant-91; have-quant-91 :ARG2 83000; have-quant-91 :unit 份; 跌-01 :temporal date-entity
  you have, the gold does not: but-91; but-91 :ARG1 跌-01; 跌-01 :ARG0 发行量; 发行量; 发行量 :possessor 刊; 跌-01 :ARG1 份; 份 :quant 83000; 跌-01 :temporal 至; 至; 至 :op1 date-entity
Sentence 11 (2007 年 7 月 ， 母公司 美国 媒体 公司 停止 了 《 世界 新闻 周报 》 的 发行 ， 不过 周报 的 网络版 仍 继续 生存 。)
  the gold has, you do not: 停止-01 :ARG0 company; identity-91 :ARG1 company; identity-91 :ARG2 公司; 发行-01 :ARG0 company; 发行-01 :aspect process; 继续-01 :ARG0 网络版; 生存-01 :aspect state; 继续-01 :temporal date-entity; 继续-01 :aspect activity
  you have, the gold does not: 停止-01 :ARG0 公司; identity-91 :ARG1 公司; identity-91 :ARG2 company; 生存-01 :aspect process; 继续-01 :mod 仍; 仍; 继续-01 :aspect process
Sentence 12 (虽然 《 世界 新闻 周报 》 宣称 他们 的 报导 都是 真实 的 （ 他们 的 标语 ： 「 只 报导 事实 ： 世界 新闻 周报 ！ 」 ） ， 不过 大)
  the gold has, you do not: 宣称-01 :ARG0 newspaper; newspaper; newspaper :name name; name; name :op1 "《"; name :op2 "世界"; name :op3 "新闻"; name :op4 "周报"; name :op5 "》"; 宣称-01 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 报导-01; have-mod-91 :ARG2 真实; 真实 ... (17 more)
  you have, the gold does not: 宣称-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number plural; 宣称-01 :ARG1 真实-01; 真实-01; 真实-01 :ARG0 报导; 报导; 报导 :possessor person; 报导 :mod 都; 真实-01 :quote 宣称-01; 真实-01 :aspect state; 标语 :possessor person; 报导-01 :ARG0 person ... (8 more)
Sentence 13 (他们 经常 报导 的 题材 有 外星人 、 古代 航天员 、 时间 旅行 、 大脚 、 欧帕兹 等 ， 他们 甚至 创造 出 一些 在 他们 的 新闻 中 重复)
  the gold has, you do not: and :op1 报导-01; 题材 :example and; 人物 :quant 一些; 一些; 出现-01 :ARG1 中; and :op2 individual-person; name :op1 "外星人"; name :op2 "P"; name :op3 "'"; name :op4 "Lod"
  you have, the gold does not: and :op1 exist-91; exist-91; exist-91 :ARG1 题材; exist-91 :ARG2 and; exist-91 :aspect state; 出现-01 :place 中; and :op2 外星人; 外星人; identity-91 :ARG1 外星人; identity-91; identity-91 :ARG2 individual-person; name :op1 "P"; name :op2 "'"; name :op3 "Lod"
Sentence 14 (其中 最大宗 可 算是 外星人 地球 活动 。)
  the gold has, you do not: 算是-01; 算是-01 :ARG0 implicit-argument; implicit-argument; have-degree-91 :ARG1 implicit-argument; have-degree-91 :ARG1 大; have-degree-91 :ARG2 最; have-degree-91 :ARG5 其中; implicit-argument :unit 宗; 宗; 算是-01 :ARG1 活动-01; 活动-01 :place planet; planet; planet :name name; name ... (2 more)
  you have, the gold does not: identity-91; identity-91 :ARG1 大宗; 大宗; have-degree-91 :ARG1 大宗; have-degree-91 :ARG2 大; have-degree-91 :ARG3 最; 其中 :part 大宗; identity-91 :ARG2 活动-01; 活动-01 :place 地球; 地球; identity-91 :aspect state
Sentence 15 (美国 前 第一夫人 希拉里 · 克林顿 就 被 指 与 外星人 P ' Lod 有 暧昧 关系 ， 后来 还 领养 外星 宝宝 。)
  the gold has, you do not: 指-02; 指-02 :ARG1 consecutive; consecutive; consecutive :op1 有-03; 有-03; 有-03 :ARG0 and; and :op1 individual-person; have-rel-role-91 :ARG1 individual-person; have-rel-role-91; have-rel-role-91 :ARG3 第一夫人; and :op2 外星人; 外星人 :name name; 有-03 :ARG1 关系; 有-03 :aspect state ... (11 more)
  you have, the gold does not: and :op1 指-01; 指-01; 指-01 :ARG1 exist-91; exist-91; exist-91 :ARG1 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 第一夫人; exist-91 :ARG2 关系; 关系 :companion 外星人; identity-91 :ARG1 外星人; identity-91; identity-91 :ARG2 individual-person; individual-person ... (4 more)
Sentence 16 (2000 年 总统大选 时 ， 该刊 报导 「 外星人 支持 布什 当 总统 」 ， 还 注销 了 双方 握手 的 合成 照片 ， 甚至 指 柯林顿 1992 )
  the gold has, you do not: and; and :op1 报导-01; 支持-01 :ARG1 当-02; 当-02; 当-02 :ARG0 individual-person; 当-02 :ARG1 总统; 报导-01 :quote 报导-01; 报导-01 :temporal event; event; event :name name; name :op1 "2000"; name :op2 "年"; name :op3 "总统大选"; and :op2 注销-00 ... (24 more)
  you have, the gold does not: consecutive; consecutive :op1 报导-01; 支持-01 :ARG1 individual-person; 当-01 :ARG0 individual-person; 当-01; 当-01 :ARG1 总统; 支持-01 :quote 报导-01; 报导-01 :temporal 时; 时; 时 :op1 总统大选; 总统大选; 总统大选 :temporal date-entity; date-entity :year 2000; consecutive :op2 注销-01 ... (26 more)
Sentence 17 (不过 周报 内容 虽然 荒唐 ， 但 其 编辑 也 有 能力 在 标题 点 出 真实 新闻 的 荒谬 与 可笑 。)
  the gold has, you do not: 周报 :part 内容; but-91 :ARG2 有-06; 有-06; 有-06 :ARG0 编辑; 编辑 :possessor 周报; 有-06 :ARG1 能力; identity-91 :ARG1 能力; identity-91; identity-91 :ARG2 点出-01; and :op1 荒谬-01; 荒谬-01; 荒谬-01 :ARG0 新闻; 荒谬-01 :aspect state; and :op2 可笑-01 ... (6 more)
  you have, the gold does not: 内容 :possessor 周报; but-91 :ARG2 拥有-01; 拥有-01; 拥有-01 :ARG0 编辑; have-org-role-91 :ARG3 编辑; have-org-role-91; have-org-role-91 :ARG2 周报; 拥有-01 :ARG1 能力; 能力 :purpose 点出-01; and :op1 荒谬; 荒谬; 新闻 :part 荒谬; and :op2 可笑; 可笑 ... (4 more)
Sentence 18 (如 全世界 在 争论 复制人 的 道德 问题 时 ， 它 在 显著 位置 刊登 一篇 「 苏联 复制 一万个 希特勒 」 。)
  the gold has, you do not: have-example-91; have-example-91 :ARG1 implicit-predicate; implicit-predicate; have-example-91 :ARG2 刊登-01; 刊登-01 :ARG2 publication; publication; publication :name name; name :op1 "「"; name :op2 "苏联"; name :op3 "复制"; name :op4 "一万个"; name :op5 "希特勒"; name :op6 "」"; publication :unit 篇 ... (11 more)
  you have, the gold does not: 刊登-01 :ARG2 篇; 篇 :quant 1; 篇 :topic 复制-01; 复制-01 :ARG0 country; country; country :name name; name :op1 "苏联"; 复制-01 :ARG1 individual-person; individual-person; individual-person :name name; name; name :op1 "希特勒"; individual-person :quant 10000; individual-person :unit 个 ... (10 more)
Sentence 19 (为了 讽刺 美国 的 外交 政策 ， 他们 也 报导 了 一篇 「 美国 买通 外星人 去 追杀 宾拉登 」 。)
  the gold has, you do not: have-reason-91; have-reason-91 :ARG1 报导-01; 报导-01 :ARG1 publication; publication; publication :name name; name :op1 "「"; name :op2 "美国"; name :op3 "买通"; name :op4 "外星人"; name :op5 "去"; name :op6 "追杀"; name :op7 "宾拉登"; name :op8 "」"; publication :unit 篇 ... (8 more)
  you have, the gold does not: 报导-01 :ARG1 篇; 篇 :quant 1; 篇 :topic 买通-01; 买通-01; 买通-01 :ARG0 country; 买通-01 :ARG1 外星人; 外星人; 买通-01 :purpose 追杀-01; 追杀-01; 追杀-01 :ARG0 外星人; 追杀-01 :ARG1 individual-person; individual-person; individual-person :name name; name :op1 "宾拉登" ... (5 more)
Sentence 20 (该刊 的 一篇 新闻 「 12 位 美国 参议员 是 外星人 ！ 」 甚至 被 好事者 贴到 了 美国 参议院 记者团 的 墙上 。)
  the gold has, you do not: 好事-00 :ARG0 者; 好事-00; 好事-00 :aspect state; 贴到-01 :ARG1 墙上; 墙上; 记者团 :place 墙上; 记者团 :place building; building; building :name name; 刊 :part 新闻; identity-91 :ARG1 新闻; identity-91 :ARG2 publication; publication; publication :name name ... (10 more)
  you have, the gold does not: 好事-01 :ARG0 者; 好事-01; 好事-01 :aspect habitual; 贴到-01 :ARG1 墙; 墙; 墙 :possessor 记者团; government-organization :part 记者团; government-organization; government-organization :name name; 新闻 :possessor 刊; 新闻 :topic identity-91; identity-91 :ARG1 参议员; 参议员; 参议员 :quant 12 ... (10 more)
Sentence 21 (某些 记者 开玩笑 的 批评 道 ， 该 新闻 至少 少算 了 三到 四个 在 参议院 中 的 外星人 。)
  the gold has, you do not: and; and :op1 批评-01; 批评-01 :manner 开玩笑-01; 开玩笑-01; 开玩笑-01 :ARG0 记者; 开玩笑-01 :aspect state; 批评-01 :aspect state; and :op2 道-01; 道-01; 道-01 :ARG0 记者; 道-01 :ARG1 算-02; 算-02; 算-02 :ARG0 新闻; 新闻 ... (18 more)
  you have, the gold does not: 批评-01 :ARG1 少算-01; 少算-01; 少算-01 :ARG0 记者; 少算-01 :ARG1 外星人; 外星人 :quant value-interval; value-interval; value-interval :op1 3; value-interval :op2 4; 外星人 :place 中; 中; 中 :op1 参议院; 参议院; 少算-01 :mod 至少; 少算-01 :quote 批评-01 ... (4 more)
Sentence 22 (在 其他 的 八卦 小报 纷纷 转向 报导 名人 隐私 与 八卦 的 同时 ， 只有 《 世界 新闻 周报 》 仍 坚持 报导 这些 为 主流 媒体 所 「 忽)
  the gold has, you do not: have-temporal-91; have-temporal-91 :ARG1 坚持-01; newspaper :mod 只有; 事件 :topic 新闻; 坚持-01 :aspect state; have-temporal-91 :ARG2 转向-01; 小报 :topic 八卦; 小报 :manner 纷纷; 转向-01 :ARG2 报导-01; 隐私 :possessor 名人; 转向-01 :aspect performance
  you have, the gold does not: 报导-01 :ARG0 newspaper; 事件 :mod 这些; 这些; 事件 :mod 新闻; 坚持-01 :mod 只有; 坚持-01 :mod 仍; 仍; 坚持-01 :temporal 同时; 同时; 同时 :op1 转向-01; 小报 :mod 八卦; 转向-01 :ARG1 报导-01; 报导-01 :ARG0 小报; 隐私 :mod 名人 ... (3 more)
Sentence 23 (据 其中 数百篇 该刊 新闻 的 作者 马克 · 米勒 所言 ， 这些 新闻 100% 是 虚构 的 。)
  the gold has, you do not: 言-02; 言-02 :ARG0 individual-person; implicit-predicate :ARG0 individual-person; implicit-predicate; implicit-predicate :ARG1 新闻; 刊 :part 新闻; 新闻 :quant 数; 数; 数 :op1 100; 新闻 :mod 其中; 其中; 言-02 :ARG1 虚构-01; 新闻 :refer-number plural; 虚构-01 :mod percentage-entity ... (1 more)
  you have, the gold does not: 言-01; 言-01 :ARG0 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 者; 者; 写-01 :ARG0 者; 写-01; 写-01 :ARG1 新闻; 新闻 :quant 数百; 数百; 新闻 :possessor 刊; 写-01 :aspect performance; 言-01 :ARG1 虚构-01 ... (3 more)
Sentence 24 (不过 内容 虽然 荒诞不经 ， 世界 新闻 周报 的 新闻 内容 仍然 严格 遵循 新闻 报导 格式 ， 有 报导 日期 、 新闻 来源 、 专家 说法 等等 )
  the gold has, you do not: but-91 :ARG1 have-mod-91; have-mod-91; have-mod-91 :ARG1 内容; have-mod-91 :ARG2 荒诞不经; 荒诞不经; have-mod-91 :aspect state; but-91 :ARG2 遵循-01; 新闻 :part 内容; newspaper :part 新闻; 报导-01 :manner 格式; 报导-01; 报导-01 :ARG1 新闻; 报导-01 :aspect process; 有-03 :ARG0 格式 ... (16 more)
  you have, the gold does not: but-91 :ARG1 荒诞不经-01; 荒诞不经-01; 荒诞不经-01 :ARG0 内容; 荒诞不经-01 :aspect state; but-91 :ARG2 and; and :op1 遵循-01; 内容 :mod 新闻; 内容 :possessor newspaper; 格式 :mod 新闻; 格式 :mod 报导; 报导; 遵循-01 :mod 仍然; 仍然; 遵循-01 :aspect state ... (12 more)
Sentence 25 (该刊 编辑 告诉 米勒 ， 他 写 的 新闻 表面 上 必须 「 看起来 有 这么 一回事 」 ， 因为 他们 必须 同时 满足 一半 认真 的 读者 ， 与 )
  the gold has, you do not: have-reason-91 :ARG1 必须-01; 必须-01; 必须-01 :ARG0 新闻; 写-01 :ARG0 individual-person; 写-01 :aspect habitual; 必须-01 :ARG1 看-05; 看-05; 看-05 :ARG0 有-04; 有-04; 有-04 :ARG1 事; 事; 事 :mod 这么; 这么; 事 :unit 回 ... (40 more)
  you have, the gold does not: have-reason-91 :ARG1 看起来-01; 看起来-01; 看起来-01 :ARG0 新闻; 写-01 :ARG0 person; person; person :refer-person 3rd; person :refer-number singular; 写-01 :aspect performance; 看起来-01 :ARG1 有-01; 有-01; 有-01 :ARG1 一回事; 一回事; 看起来-01 :manner 表面; 表面 ... (26 more)
Sentence 26 (一位 编辑 受访 时 曾 回忆 他 写过 的 一个 「 新闻 」 ： 「 一个人 节食 到 太 饿 了 ， 以致于 拿着 斧头 追着 侏儒 跑 ， 因为 他 把)
  the gold has, you do not: identity-91 :ARG1 新闻; identity-91; identity-91 :ARG2 have-reason-91; have-reason-91; have-reason-91 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 追-01; 追-01 :ARG0 individual-person; individual-person; individual-person :refer-person 3rd; individual-person :refer-number singular; 追-01 :aspect endeavor; 追-01 :manner 拿-03; 拿-03 ... (48 more)
  you have, the gold does not: 写-01 :ARG1 新闻; 新闻 :topic consecutive; consecutive; consecutive :op1 节食-01; 节食-01 :ARG0 一个人; 一个人; 节食-01 :extent 饿; 饿; 饿 :degree intensifier; 节食-01 :quote 回忆-01; 节食-01 :aspect process; consecutive :op2 追-01; 追-01 :ARG0 一个人; 追-01 :instrument 斧头 ... (20 more)
Sentence 27 (在 2004 年 以前 ， 《 世界 新闻 周报 》 从不 公开 怀疑 自己 报导 的 真实性 。)
  the gold has, you do not: 怀疑-01 :ARG1 真实性; 真实性; 真实性 :possessor 报导-01; 报导-01 :aspect habitual; 怀疑-01 :temporal 从; 怀疑-01 :aspect state
  you have, the gold does not: 怀疑-01 :polarity -; 怀疑-01 :ARG1 真实-01; 真实-01; 真实-01 :ARG0 报导-01; 报导-01 :aspect performance; 真实-01 :aspect state; 怀疑-01 :frequency 从; 怀疑-01 :aspect habitual
Sentence 28 (不过 2004 年 开始 ， 该刊 开始 加注 警语 ： 「 为了 娱乐 起见 ， 请 读者 暂时 抛开 自己 的 不信任 」 。)
  the gold has, you do not: identity-91 :ARG1 警语; identity-91; 抛开-01 :ARG1 identity-91; 抛开-01 :ARG1 信任-01; 信任-01; 信任-01 :ARG0 者; 信任-01 :polarity -; 信任-01 :aspect process; 抛开-01 :reason 娱乐; 娱乐; 抛开-01 :aspect process; 抛开-01 :mode imperative; 加注-00 :aspect habitual; 开始-01 :temporal 开始 ... (3 more)
  you have, the gold does not: but-91; but-91 :ARG1 开始-01; 加注-00 :ARG0 刊; 警语 :topic 抛开-01; 读-01 :aspect habitual; 抛开-01 :ARG1 不信任; 不信任; 不信任 :possessor 者; 抛开-01 :purpose 娱乐-01; 娱乐-01; 娱乐-01 :aspect process; 抛开-01 :aspect performance; 加注-00 :aspect performance; 开始-01 :temporal date-entity ... (1 more)
Sentence 29 (由于 《 世界 新闻 周报 》 的 新闻 「 看起来 有 这么 一回事 」 ， 有时 会 导致 了 不明就里 的 中文 媒体 引用 报导 ， 成为 网络 谣言 )
  the gold has, you do not: have-reason-91 :ARG1 consecutive; consecutive; consecutive :op1 导致-01; 媒体 :medium 中文; 引用-01 :ARG1 新闻; 引用-01 :mod 不明就里; 不明就里; and :op2 报导-01; 报导-01; 报导-01 :ARG0 媒体; 报导-01 :ARG1 新闻; 报导-01 :mod 不明就里; 报导-01 :aspect performance; consecutive :op2 成为-01 ... (23 more)
  you have, the gold does not: have-reason-91 :ARG1 导致-01; 导致-01 :ARG0 thing; thing; thing :refer-person 3rd; thing :refer-number singular; 媒体 :mod 中文; 不明就里-01 :ARG0 媒体; 不明就里-01; 不明就里-01 :aspect state; 引用-01 :ARG1 报导; 报导; and :op2 成为-01; 成为-01 :ARG0 报导; 谣言 :mod 网络 ... (15 more)
Sentence 30 (其中 最 著名 的 就是 「 木乃伊 怀孕 」 的 新闻 。)
  the gold has, you do not: 著名-01 :ARG0 新闻; identity-91 :ARG1 新闻; identity-91 :ARG2 怀孕-01; 怀孕-01 :aspect process; 著名-01 :mod 其中
  you have, the gold does not: identity-91 :ARG1 thing; thing; have-degree-91 :ARG1 thing; 其中 :part thing; identity-91 :ARG2 新闻; 新闻 :topic 怀孕-01; 怀孕-01 :aspect state; identity-91 :aspect state
Sentence 31 (该 新闻 表示 一个 出土 的 木乃伊 响应 了 博物馆 看守人 「 爱 的 呼唤 」 ， 甚至 怀 了 看守人 的 孩子 。)
  the gold has, you do not: 表示-01 :ARG1 consecutive; consecutive; consecutive :op1 响应-01; 呼唤-01 :topic 爱; 呼唤-01 :possessor 人; 人; 看守-01 :ARG0 人; 看守-01; 看守-01 :ARG1 博物馆; 看守-01 :aspect habitual; 呼唤-01 :aspect performance; 呼唤-01 :quote 表示-01; consecutive :op2 怀-02; 孩子 :possessor 人 ... (1 more)
  you have, the gold does not: 表示-01 :ARG1 and; and; and :op1 响应-01; 呼唤-01 :ARG0 看守人; 看守人; 看守人 :mod 博物馆; 呼唤-01 :ARG1 爱; and :op2 怀-02; 孩子 :possessor 看守人; 怀-02 :aspect state
Sentence 32 (此 新闻 历经 了 香港 《 文汇报 》 与 中国 新浪网 的 报导 与 大量 信件 转寄 ， 流传 甚广 ， 被 评为 「 2002 年 十大 假 新闻 」 )
  the gold has, you do not: newspaper :place city; city; city :name name; 报导-01 :aspect performance; 报导-01 :ARG0 newspaper; newspaper; newspaper :name name; name :op1 "新浪网"; newspaper :place country; name; 报导-01 :aspect performance; 转寄-00 :aspect performance; 流传-01 :degree intensifier; 流传-01 :aspect state ... (9 more)
  you have, the gold does not: newspaper :place country-region; country-region; country-region :name name; 报导-01 :ARG0 新浪网; 新浪网; 新浪网 :place country; 流传-01 :extent 广; 广; 流传-01 :aspect process; 评为-01 :ARG2 新闻; 新闻 :mod 之一; 之一
Sentence 33 (该 新闻 直到 2012 年 仍 为 凤凰网 所 引用 。)
  the gold has, you do not: 引用-01 :ARG0 newspaper; newspaper; newspaper :name name; 引用-01 :aspect performance
  you have, the gold does not: 引用-01 :ARG0 company; company; company :name name; 引用-01 :aspect process
Sentence 34 (《 大纪元 时报 》 引用 报导 ， NASA 早 在 1993 年 就 拍 到 一张 「 宇宙 天国 」 的 照片 。)
  the gold has, you do not: consecutive; consecutive :op1 引用-01; 引用-01 :ARG1 implicit-argument; implicit-argument; consecutive :op2 报导-01; 报导-01 :ARG0 newspaper; 报导-01 :ARG1 拍-01; 拍-01; 拍-01 :ARG0 government-organization; 拍-01 :ARG1 天国; 天国 :place 宇宙; 拍-01 :ARG2 照片; 拍-01 :temporal date-entity; 拍-01 :aspect performance ... (1 more)
  you have, the gold does not: 引用-01 :ARG1 报导-01; 报导-01 :ARG1 拍到-01; 拍到-01; 拍到-01 :ARG0 government-organization; 拍到-01 :ARG1 照片; 照片 :topic 天国; 天国 :mod 宇宙; 拍到-01 :temporal date-entity; 拍到-01 :mod 早; 早; 拍到-01 :mod 就; 就; 拍到-01 :quote 引用-01; 拍到-01 :aspect performance
Sentence 35 (据传 这张 黑暗 中 散发 璀璨 光芒 的 天国 城市 照 ， 是 16 年前 NASA 通过 哈伯 望远镜 所 摄得 ， 不但 引起 美国 前 总统 柯林顿 )
  the gold has, you do not: and :op1 摄-00; 摄-00; 摄-00 :ARG0 government-organization; 摄-00 :ARG2 照; 照 :unit 张; 张; 照 :mod 这; 这; 照 :topic 城市; 散发-01 :ARG0 城市; 光芒 :mod 璀璨; 璀璨; 散发-01 :aspect state; 散发-01 :place 黑暗中 ... (21 more)
  you have, the gold does not: and :op1 摄-01; 摄-01; 摄-01 :ARG0 government-organization; 摄-01 :ARG1 照; 照 :mod 这张; 这张; 照 :mod 城市; 散发-01 :ARG0 照; 璀璨-01 :ARG0 光芒; 璀璨-01; 璀璨-01 :aspect state; 散发-01 :place 中; 中; 中 :op1 黑暗 ... (20 more)
Sentence 36 (《 大纪元 时报 》 引用 报导 ， 1995 年 一位 美国 天文 学家 克芬德 · 路丁 博士 公布 了 他 的 惊人 发现 ， 声称 他 在 观察 火星 )
  the gold has, you do not: and :op1 引用-01; 引用-01 :ARG1 implicit-argument; implicit-argument; and :ARG1 报导-01; 报导-01 :ARG0 newspaper; and; name :op4 "博士"; identity-91 :ARG2 天文学家; 天文学家; 天文学家 :place country; 天文学家 :quant 1; 天文学家 :unit 位; 公布-01 :ARG1 thing; thing ... (31 more)
  you have, the gold does not: 引用-01 :ARG1 报导-01; identity-91 :ARG2 博士; 博士; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 学家; 学家; 学家 :mod 天文; 天文; 学家 :quant 1; 学家 :unit 位; 学家 :place country; 公布-01 :ARG1 发现; 发现 ... (21 more)
Sentence 37 (《 大纪元 时报 》 引用 报导 ， 以 大篇幅 刊载 了 一张 在 巴格达 上空 的 照片 ， 照片 酷似 撒旦魔 狰狞 的 脸庞 。)
  the gold has, you do not: and :op1 and; and; and :op1 引用-01; and :op2 报导-01; 报导-01 :ARG0 newspaper; 报导-01 :aspect performance; and :op2 刊载-01; newspaper; 撒旦魔 :part 脸庞; 照片 :topic 上空; city :part 上空
  you have, the gold does not: 引用-01 :ARG1 报导-01; 报导-01 :ARG1 and; and :op1 刊载-01; 照片 :place 上空; 上空 :op1 city; 刊载-01 :quote 引用-01; and :op2 酷似-01; 脸庞 :possessor 撒旦魔; 酷似-01 :quote 引用-01
Sentence 38 (该文 的 大 标题 为 撒旦魔 的 脸庞 出现 在 伊拉克 。)
  the gold has, you do not: 文 :part 标题; 出现-01 :ARG0 country; 出现-01 :ARG1 脸庞; 脸庞 :part 撒旦魔; 出现-01 :aspect state
  you have, the gold does not: 标题 :possessor 文; 出现-01 :ARG0 脸庞; 脸庞 :possessor 撒旦魔; 出现-01 :place country; 出现-01 :aspect performance
Sentence 39 (该文 右下角 特意 同时 刊登 伊拉克 前 总统 萨达姆 的 照片 。)
  the gold has, you do not: 右下角 :part 文; 照片 :topic individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 country; have-org-role-91 :ARG3 总统
  you have, the gold does not: 文 :part 右下角; 照片 :possessor individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 总统; 总统 :place country
Sentence 40 (《 大纪元 时报 》 引用 报导 ， NASA 拍到 一张 地球 卫星 云图 ， 上面 惊现 邪恶 的 撒旦 脸孔 ， 这张 脸 整整 覆盖 了 半颗 地球 ，)
  the gold has, you do not: 拍到-01 :ARG1 卫星云图; 卫星云图; 卫星云图 :topic planet; planet; planet :name name; name; name :op1 "地球"; 卫星云图 :quant 1; 卫星云图 :unit 张; 拍到-01 :quote 报导-01; and :op2 现-01; 现-01; 现-01 :ARG0 上面; 上面 ... (57 more)
  you have, the gold does not: 拍到-01 :ARG1 云图; 云图; 云图 :quant 1; 云图 :unit 张; 云图 :mod 卫星; 卫星; 云图 :topic 地球; 地球; 惊现-01 :place 云图; 惊现-01; 惊现-01 :ARG1 脸孔; 脸孔 :mod 撒旦; 惊现-01 :aspect performance; 拍到-01 :quote 引用-01 ... (45 more)
Sentence 41 (尽管 当局 认为 照片 不具 任何 意义 ， 前 美国 总统 柯林顿 仍 要求 把 照片 复制 给 葛培理 牧师 、 教宗 若望 保禄 二世 等 具 影响力 的)
  the gold has, you do not: but-91 :ARG1 要求-03; 要求-03; 要求-03 :ARG0 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 country; have-org-role-91 :ARG3 总统; 要求-03 :ARG1 consecutive; consecutive; consecutive :op1 复制-01; 复制-01 :quote implicit-predicate; consecutive :op2 给-01; 给-01; 给-01 :ARG1 照片 ... (12 more)
  you have, the gold does not: but-91 :ARG1 认为-01; 意义 :quant 任何; 具-01 :quote 认为-01; 认为-01 :aspect performance; but-91 :ARG2 要求-02; 要求-02; 要求-02 :ARG0 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 总统; 总统 :place country; 要求-02 :ARG1 person; person; person :refer-person 3rd ... (10 more)
Sentence 42 (《 人民报 》 、 《 大纪元 时报 》 、 新唐人 电视 引用 报导 ， 在 拿破仑 头骨 上 发现 被 外星人 植入 的 芯片 ， 该 芯片 的 制造 技术)
  the gold has, you do not: name :op1 "人民报"; name :op1 "大纪元"; name :op2 "时报"; and :op3 newspaper; newspaper; newspaper :name name; 报导-01 :ARG1 have-reason-91; have-reason-91; have-reason-91 :ARG1 引起-01; have-reason-91 :ARG2 and; 植入-00 :aspect performance; 发现-01 :place 上; 头骨 :part individual-person; 达-01 :ARG0 person ... (6 more)
  you have, the gold does not: and :op1 引用-01; name :op1 "《"; name :op2 "人民报"; name :op3 "》"; name :op1 "《"; name :op2 "大纪元"; name :op3 "时报"; name :op4 "》"; and :op3 company; company; company :name name; 报导-01 :ARG1 and; and; 芯片 :place 上 ... (20 more)
Sentence 43 (俄罗斯 应用 飞碟学 学会 会长 、 俄罗斯 科学院 院士 弗拉季米尔 ． 阿扎扎 称 ， 法国 科学家 曾 对 拿破仑 的 遗骸 进行 过 秘密 检查 ， 结)
  the gold has, you do not: 称-02; 称-02 :ARG0 individual-person; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 academic-organization; academic-organization; academic-organization :name name; name :op2 "应用"; name :op3 "飞碟学"; name :op4 "学会"; have-org-role-91 :ARG1 individual-person; have-org-role-91 :ARG2 academic-organization; academic-organization; academic-organization :name name; name :op1 "俄罗斯" ... (18 more)
  you have, the gold does not: 称-01; 称-01 :ARG0 individual-person; identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 会长; have-org-role-91 :ARG2 学会; 学会; 学会 :mod 飞碟学; 飞碟学; 学会 :mod 应用; 应用; 学会 :place country; identity-91 :ARG1 individual-person; identity-91 ... (21 more)
Sentence 44 (《 大纪元 时报 》 引用 报导 ， 1987 年 ， 前 苏联 科学家 公布 了 一条 十分 惊人 的 消息 ， 在 月球 背向 地球 一面 的 火山口 中 )
  the gold has, you do not: 科学家 :place country-region; country-region; country-region :name name; name :op1 "前"; name :op2 "苏联"; identity-91 :ARG1 消息; identity-91; identity-91 :ARG2 停放-01; 轰炸机 :temporal date-entity; date-entity :era 二战时期; 二战时期; 中 :op1 口; 口; 口 :part 火山 ... (21 more)
  you have, the gold does not: 科学家 :mod 前; 前; 科学家 :place country; name :op1 "苏联"; 消息 :mod 惊人; 消息 :topic 停放-01; country; country :name name; 轰炸机 :temporal 时期; 时期; 时期 :mod 二战; 二战; 中 :op1 火山口; 火山口 ... (8 more)
Sentence 45 (这个 消息 是 前 苏联 科学家 从 人造 卫星 发回 的 一组 照片 得知 的 。)
  the gold has, you do not: 科学家 :place country-region; country-region; country-region :name name; name :op1 "前"; name :op2 "苏联"; 发回-01 :ARG3 卫星; 人造-01 :ARG0 卫星; 人造-01; 人造-01 :aspect state; 发回-01 :quote implicit-predicate; 得知-01 :quote implicit-predicate; implicit-predicate
  you have, the gold does not: 科学家 :mod 前; 前; 科学家 :place country; country; country :name name; name :op1 "苏联"; 发回-01 :ARG0 卫星; 卫星 :mod 人造; 人造
Sentence 46 (据 照片 显示 ， 这 架飞机 的 机身 和 机翼 上 有 明显 的 美国 空军 标志 ， 飞机 的 有些 地方 已 被 陨石 破坏 ， 但 机体 依然 完好 )
  the gold has, you do not: 显示-01 :ARG1 and; exist-91 :ARG0 and; and :op1 上; 上 :op1 机身; 飞机 :unit 架; 架; and :op2 上; 上; 上 :op1 机翼; exist-91 :ARG1 标志; 标志 :topic armed-organization; armed-organization; armed-organization :name name; name :op2 "空军" ... (8 more)
  you have, the gold does not: but-91 :ARG1 and; exist-91 :ARG1 上; 上 :op1 and; and :op1 机身; and :op2 机翼; exist-91 :ARG2 标志; 标志 :mod 空军; 空军; 空军 :place country; country; country :name name; 明显-01 :ARG0 标志; 明显-01; 明显-01 :aspect state ... (7 more)
Sentence 47 (然而 ， 1988 年 7 月 ， 这架 飞机 竟然 从 月球山 神秘 地 消失 了 ， 令 科学家 们 大惑不解 。)
  the gold has, you do not: but-91 :ARG1 消失-01; 飞机 :mod 这; 这; 飞机 :unit 机; 机; 消失-01 :place 山; 山; 山 :place planet; planet; planet :name name; name; name :op1 "月球"; 大惑不解-01 :cause 消失-01; 大惑不解-01 ... (5 more)
  you have, the gold does not: but-91 :ARG1 and; and; and :op1 消失-01; 飞机 :mod 这架; 这架; 消失-01 :source 月球山; 月球山; and :op2 令-01; 令-01; 令-01 :ARG0 消失-01; 令-01 :ARG1 科学家; 令-01 :ARG2 大惑不解; 大惑不解; 大惑不解 :ARG0 科学家 ... (1 more)
Sentence 48 (环球网 引用 报导 ， 约瑟夫 · 肯尼迪 在 20 世纪 30 年代 曾任 驻 英国 大使 时 ， 曾 拒绝 为 500 名 被 送 进 纳粹 死亡 集中营 )
  the gold has, you do not: 引用-01 :ARG0 newspaper; newspaper; newspaper :name name; have-reason-91 :ARG1 诅咒-01; 诅咒-01 :quote 报导-01; have-reason-91 :ARG2 拒绝-01; 送进-01 :ARG1 人; 送进-01; 送进-01 :ARG1 集中营; 集中营; 集中营 :mod political-party; political-party; political-party :name name; 集中营 :mod 死亡 ... (17 more)
  you have, the gold does not: 引用-01 :ARG0 company; company; company :name name; have-reason-91 :ARG1 拒绝-01; 曾任-01 :ARG0 individual-person; 曾任-01; 曾任-01 :ARG1 大使; have-org-role-91 :ARG3 大使; have-org-role-91; have-org-role-91 :ARG2 country; 曾任-01 :temporal date-entity; 曾任-01 :aspect state; 派发-01 :ARG0 individual-person; 送-01 :ARG1 人 ... (14 more)
Sentence 49 (《 大纪元 时报 》 、 《 自由 时报 》 引用 报导 ， 据 美国 世界 新闻 周报 报导 ， 传 恐怖 首脑 宾拉登 下令 八千名 身染 艾滋 的 美女 )
  the gold has, you do not: 报导-01 :ARG1 and; and :op1 据-02; 据-02; 据-02 :ARG1 报导-01; 报导-01; 据-02 :aspect state; and :op2 传-01; 传-01; 传-01 :ARG1 下令-01; 首脑 :mod 恐怖-01; 恐怖-01; 下令-01 :ARG1 美女; 大兵 :place country; 勾引-01 :aspect process ... (25 more)
  you have, the gold does not: 报导-01 :ARG1 下令-01; 首脑 :mod 恐怖; 恐怖; 下令-01 :ARG1 勾引-01; 身染-01 :ARG0 美女; 身染-01; 身染-01 :ARG1 艾滋; 艾滋; 大兵 :mod country; 勾引-01 :place and; and :op1 夜总会; and :op2 酒吧; 勾引-01 :manner 专门; 勾引-01 :purpose and ... (11 more)
Sentence 50 (《 时代 商报 》 引用 报导 ， 美国 总统 布什 因为 美国 国债 数字 庞大 ， 要 把 夏威夷 卖 给 日本 还债 ， 新闻 并 置于 该报 的 头版 )
  the gold has, you do not: have-org-role-91 :ARG1 individual-person; have-org-role-91; have-org-role-91 :ARG2 country; have-org-role-91 :ARG3 总统; 卖-01 :ARG1 state; state; state :name name; 卖-01 :quote 报导-01; 卖-01 :aspect process; 还债-01 :quote 报导-01; 数字 :topic 国债; 国债 :possessor country; country; country :name name ... (15 more)
  you have, the gold does not: identity-91 :ARG1 individual-person; identity-91; identity-91 :ARG2 总统; 总统 :place country; 卖-01 :ARG1 island; island; island :name name; 还债-01 :ARG0 individual-person; 卖-01 :quote 引用-01; 卖-01 :aspect performance; 数字 :mod 国债; 数字 :place country; 庞大-01 :aspect state; and :op2 置于-01 ... (18 more)
Sentence 51 (新华网 、 《 东森 新闻 报 》 、 中央 电视台 网站 等 引用 报导 ， 形容 了 美国 白宫 安全 官员 开除 了 一 年轻 女 实习生 ， 因为 她 )
  the gold has, you do not: 引用-01; 引用-01 :ARG0 and; and :op1 newspaper; newspaper; newspaper :name name; and :op3 newspaper; newspaper; newspaper :name name; name :op3 "网站"; 引用-01 :ARG1 报导-01; 报导-01; 形容-01 :ARG0 报导-01; 形容-01 :ARG1 have-reason-91; 官员 :place building ... (23 more)
  you have, the gold does not: 形容-01 :ARG0 and; and :op1 company; company; company :name name; and :op3 网站; 网站; 网站 :mod company; company; company :name name; 形容-01 :ARG1 and; and :op1 have-reason-91; have-org-role-91 :ARG3 官员; have-org-role-91; have-org-role-91 :ARG2 building ... (16 more)
Document-level relations (a node is written concept(sentence))
  the gold has, you do not: (document-creation-time :before 发行-01(s1)); (发行-01(s1) :overlap 停止-01(s1)); (闻名-01(s1) :contained 发行-01(s1)); (发行-01(s1) :overlap 报导-01(s1)); (author :full-affirmative 发行-01(s1)); (author :full-affirmative 报导-01(s1)); (document-creation-time :before 综合-01(s2)); (综合-01(s2) :overlap 经-01(s2)); (经-01(s2) :overlap 查证-01(s2)); (author :partial-affirmative 查证-01(s2)); (拥有-01(s3) :overlap 属-02(s3)); (author :full-affirmative 属-02(s3)); (document-creation-time :depends-on 停刊-01(s4)); (停刊-01(s4) :overlap 继续-01(s4)); (继续-01(s4) :overlap 发行-01(s4)); (author :full-affirmative 发行-01(s4)); (document-creation-time :depends-on 称为-01(s5)); (称为-01(s5) :overlap 富-01(s5)); (author :full-affirmative 富-01(s5)); (document-creation-time :before date-entity(s6)); (date-entity(s6) :overlap 创刊-01(s6)); (document-creation-time :before 创立-01(s7)); (创立-01(s7) :overlap 创始-00(s7)); (创立-01(s7) :overlap 容纳-01(s7)); (容纳-01(s7) :overlap 符合-01(s7)); (创立-01(s7) :overlap 运用-01(s7)); (运用-01(s7) :before 遗留-01(s7)); (创立-01(s7) :before 改为-01(s7)) ... (532 more)
  you have, the gold does not: (document-creation-time :overlap identity-91(s1)); (document-creation-time :before 停止-01(s1)); (document-creation-time :overlap 综合-01(s2)); (document-creation-time :overlap 停刊-01(s4)); (document-creation-time :overlap 继续-01(s4)); (document-creation-time :before 称为-01(s5)); (document-creation-time :before 创刊-01(s6)); (创刊-01(s6) :after 创立-01(s7)); (newspaper(s7) :same-entity newspaper(s7)); (创立-01(s7) :after 成为-01(s8)); (author :full-affirmative 成为-01(s8)); (document-creation-time :before 达到-01(s9)); (newspaper(s7) :same-entity newspaper(s9)); (达到-01(s9) :after 跌-01(s10)); (跌-01(s10) :after 停止-01(s11)); (newspaper(s9) :same-entity newspaper(s11)); (宣称-01(s12) :full-affirmative 真实-01(s12)); (author :full-affirmative 为-02(s12)); (document-creation-time :before 创造-01(s13)); (author :full-affirmative exist-91(s13)); (author :full-affirmative identity-91(s14)); (document-creation-time :before 指-01(s15)); (author :partial-affirmative exist-91(s15)); (author :full-affirmative 报导-01(s16)); (author :full-affirmative 注销-01(s16)); (author :full-affirmative 指-01(s16)); (author :full-affirmative 拥有-01(s17)); (document-creation-time :before 批评-01(s21)) ... (72 more)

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
