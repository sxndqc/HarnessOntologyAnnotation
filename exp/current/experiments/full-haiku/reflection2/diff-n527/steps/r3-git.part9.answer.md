## Errors

- **Structure (both runs, again the biggest loss).** Run 2 left sentences 22, 28 and 32–59 empty. Run 1 lost sentences 17, 24, 29–31, 33–37, 42–44, 49–50, 53–54 and 56. The forms that broke them:
  - concepts with spaces in them: `(十多分钟 后)`, `(不久 后)`, `(早 在 1966 年)`, `(道别 外)`, `(3 天)`, `(猪 奴隶)`, `(化学 反应)`, `(1931 年 上映 的 科学 怪人)`, `(把 这 集 设在 — 时代背景)`, `(以 … 为主)`;
  - bare nodes: `:ord (ordinal-entity …)`, `:unit (台)`, `:unit (公里)`, `(identity-91`, `(and`, `(智慧)`;
  - `?` roles: `:poss?`, `:location?`, `:ARG0-of? )`, `: ??`;
  - invented relations: `:location`, `:accompany`, `:and-js`, `:consequence`, `:contrast`;
  - a second top-level graph (sentence 23), a `# Note:` line, an extra `)`, and an invented `首领-marker`.
- **Temporal triples in an episode recap.** The gold chains the plot part (sentences 5–30) across sentences as (previous :after current), as in narrated fiction. Run 2 did that. Run 1 gave each sentence its own document-creation-time link, which is what the current note told it to do. For the production-history and review part (sentences 31–59), the gold gives each sentence its own (document-creation-time :before e). So the current note is wrong for the plot half.
- **Sequential plot clauses.** The gold joins them with consecutive (sentences 8, 9, 13, 23, 24, 26, 29, 30). Both runs wrote and.
- **试图 V.** The gold makes 试图-01 the head, with V as its ARG1. Both runs wrote :mod (试图) or :purpose instead.
- **故 / 于是 / 因而 / 故此 / 为此.** The gold writes have-reason-91 for these (sentences 10, 25, 35, 36, 19). The runs wrote and, consecutive or :mod (故).
- **协助 X V.** The gold writes 协助-02 (ARG0 helper, ARG1 person helped, ARG2 the task). Both runs wrote 协助-01.
- **Series and episode numbers.** The gold writes 系列 3 as :ord (ordinal-entity :value 3); both runs wrote :quant 3. For 名列 第 7 the gold puts the ordinal as ARG1, with the chart as :place.
- **Coreference and modality slips.** Run 1 pointed coref triples at an event (s9c) and at a name node (s9gn). Run 2 gave one negated event both full-affirmative and full-negative.

## Edits

```json
[
  {"op": "modify",
   "old": "- A recap of a TV season, competition, episode plot or production history (天桥 骄子 第十一季, 本次 挑战, an episode's plot, filming and reviews) is past, even when it uses 会 / 可 / 须: link each main event as (document-creation-time :before e), not :overlap. In such a recap, 会 and 可 are NOT nodes: write no :mod (会) and no :mod (可). The 会 events (获得, 得到, 穿, 采用, 协助, 选出) take :aspect performance, never process or activity. 可 V shows up only as (author :neutral-affirmative V). 须-01 stays (state), with its embedded events as performance. Give each sentence's main event its own document-creation-time parent, then chain that sentence's other events to it. Do not chain main events across sentences instead (run 2 of doc 16 chained s5 → s6 → … → s59). Write temporal and modal triples for EVERY sentence down to the last one: run 1 of doc 16 stopped after sentence 18.",
   "new": "- A recap of a TV season, competition, episode plot or production history (天桥 骄子 第十一季, 本次 挑战, an episode's plot, filming and reviews) is past, even when it uses 会 / 可 / 须. In such a recap, 会 and 可 are NOT nodes: write no :mod (会) and no :mod (可). The 会 events (获得, 得到, 穿, 采用, 协助, 选出) take :aspect performance, never process or activity. 可 V shows up only as (author :neutral-affirmative V). 须-01 stays (state), with its embedded events as performance. Temporal links: the sentences that RETELL AN EPISODE'S PLOT (doc 16, sentences 5–30) are chained like narrated fiction, (previous-sentence event :after current event), with (document-creation-time :before e) only on the first plot event. The sentences on production, filming, ratings and reviews (doc 16, sentences 31–59) each get their own (document-creation-time :before main), with that sentence's other events chained to its main event. Write temporal and modal triples for EVERY sentence down to the last one.",
   "why": "The doc 16 gold chains the plot sentences and uses document-creation-time only for the production and review sentences; the old line forbade the chaining"},
  {"op": "add",
   "new": "- Plot narration (doc 16 gold): sequential clauses of a plot (A ， 并 B; A 后 B; A ， B ， C 离开) → consecutive, not and. 试图 V → (试图-01 :ARG0 x :ARG1 V :aspect endeavor or performance) as the head, never :mod (试图) or :purpose V. 故 / 于是 / 因而 / 故此 between clauses → (have-reason-91 :ARG1 result :ARG2 cause) as the root; 为此 at the start of a clause → :purpose or :reason (thing :refer-person 3rd :refer-number singular). 协助 X V → (协助-02 :ARG0 helper :ARG1 X :ARG2 V); 协助-01 only when no person helped is named. 不 敌 → 不敌-01 (ARG0 the loser, ARG1 the stronger side).",
   "why": "Both runs of doc 16 used and, :mod 试图, consecutive for 故, and 协助-01 where the gold did otherwise"},
  {"op": "add",
   "new": "- 系列 3 的 第 5 集 → (集 :ord (ordinal-entity :value 5) :part (系列 :ord (ordinal-entity :value 3) :part (show …))); a series number is :ord, never :quant 3. 名列 第 7 → (名列-01 :ARG0 show :ARG1 (ordinal-entity :value 7) :place (排行榜 …)). 设在 1930 年 → :ARG2 (date-entity :year 1930); 1930 年代 → (date-entity :era 1930); 大 萧条 as a period → (date-entity :era (大萧条)).",
   "why": "Both runs wrote :quant 3, a bare 1930年 node and the ordinal on the chart in doc 16"},
  {"op": "add",
   "new": "- Doc 16 again lost most of its graphs: run 2 left sentences 32–59 empty and run 1 lost about 20 sentences. One bad node scores the whole sentence as nothing. The forms that did it: phrases as concepts (`(十多分钟 后)`, `(不久 后)`, `(早 在 1966 年)`, `(道别 外)`, `(3 天)`, `(猪 奴隶)`, `(化学 反应)`, `(以 … 为主)`); bare `:ord (ordinal-entity …)` and `:unit (台)`; `?` roles (`:poss?`, `:location?`, `:ARG0-of? )`); invented `:location`, `:accompany`, `:and-js`, `:consequence`, `:contrast`; an extra `)` or a second top-level graph; a `# Note:` line. The right forms: 十多 分钟 后 → (后 :op1 (temporal-quantity :quant (十多) :unit (分钟))); 不久 后 → (后 :op1 (不久)); 3 天 → (temporal-quantity :quant 3 :unit (天)); 猪 奴隶 → (奴隶 :mod (猪)); with Y → :companion; 位于 X → (位于-01 :ARG1 X). If you cannot build a part, leave it out: never write a fragment.",
   "why": "Structural failures again cost both runs of doc 16 most of their score"}
]
```