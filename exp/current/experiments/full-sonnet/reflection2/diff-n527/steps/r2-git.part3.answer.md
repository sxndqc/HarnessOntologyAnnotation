## Errors
- **Modal strength of 难以 and 无法.** Gold doc 8 (s12 难以 大幅 提早 应对, s13 无法 … 预告) wrote the event with `:polarity -` and `(author :full-negative …)`. The notes say `partial-negative`, and both runs followed them. The notes are wrong here.
- **可能 and 似乎.** Gold doc 9 s10 (可能 要 高 得 多) and doc 8 s11 (似乎 … 没有 关系) gave the event `(author :neutral-affirmative …)`. The runs used `partial-affirmative` or full, with the speaker as conceiver.
- **Reported speech in news.** Both runs put `:quote` on every content event and made 指/表示/写道/估计 the conceivers. Gold docs 8 and 9 have almost no `:quote` and attach everything to the author. The reported-speech note pushes the annotator the wrong way for news.
- **Entity types.** Gold doc 9 typed 缅军, 钦兰 国防军, 若开军 and 人民 防卫军 as `military` every time; the runs wrote `armed-organization`, following the notes. Gold doc 8 typed 天文台 as `organization`; the runs wrote `government-organization`. Gold doc 8 made 香港 a `city`; the notes say `country-region`, and run 1 followed them.
- **尽管 X with no 但.** Gold used `:concession` (doc 9 s10) or `have-concession-91` (s11). The runs used `but-91`, because the notes' 虽然/尽管 rule says but-91.
- **Lexical choices the gold made that both runs missed:**
  - 水浸 → `(浸-01 :ARG2 (水))`.
  - 超过 N → `超过-01`, not `逾-01`.
  - 无需 上班 → `(上班-01 :polarity -)`, not 需要-02 or 无需-01.
  - 不战而降 → one predicate, `不战而降-01`.
  - 降 暴雨 → `降-01`.
- **受 X 影响.** It should be `:cause` on the result event, but both runs again wrote `:reason` (doc 8 s2).
- **开始 + V.** Gold makes V the main event, with `:ARG1-of (开始-01)` (doc 9 s6 and s13). The runs made 开始-01 the root.
- **Times.**
  - Weekday and part of day: gold wrote `(date-entity :weekday (星期五) :dayperiod (下午))`. Run 1 wrote nested `:temporal` nodes.
  - Clock times: gold doc 8 used the form `23h44m` / `00h15m` / `05h30m`, inside a date-entity.
- **首次.** Gold wrote `:ord (ordinal-entity :value 1 :unit (次))`; run 1 wrote `:temporal (首次)`.

## Edits
```json
[
  {"op": "modify", "old": "  - 可 as a predicate → `可-02`. 不太可能 → `neutral-negative`. 难以/无法 → `partial-negative`.", "new": "  - 可 as a predicate → `可-02`. 不太可能 → `neutral-negative`. 难以/无法 + V → the V with `:polarity -` and `(author :full-negative V)` (gold doc 8 s12, s13). 可能/似乎/或许 + V → `(author :neutral-affirmative V)`, never partial-affirmative, never the speaker as conceiver.", "why": "Gold doc 8 gave 难以/无法 full-negative, and docs 8 and 9 gave 可能/似乎 neutral-affirmative; the runs followed the old note"},
  {"op": "modify", "old": "- **Reported speech:** every event inside the content of 称/表示/声称/告诉/写道/宣布 carries `:quote <the reporting event's variable>`.", "new": "- **Reported speech:** in stories and plot summaries, every event inside the content of 称/表示/声称/告诉/写道/宣布 carries `:quote <the reporting event's variable>`. In news and wiki text (指, 表示, 写道, 估计, 说 by officials or agencies) write no `:quote` on the content events, and attach them to `author` (gold docs 8 and 9).", "why": "Both runs put :quote and speaker conceivers everywhere in news docs 8 and 9; the gold did not"},
  {"op": "modify", "old": "  - NASA, 国务院, 白厅 → `government-organization`; armies → `armed-organization`; parties → `political-party`; bands → `social-group`; a named concert or tour → `event`; a named final or cup → `game`.", "new": "  - NASA, 国务院, 白厅 → `government-organization`; armies, militias and rebel forces (缅军, X 国防军, 若开军, 人民 防卫军) → `military`, never armed-organization; an agency such as 天文台 → `organization`; parties → `political-party`; bands → `social-group`; a named concert or tour → `event`; a named final or cup → `game`.", "why": "Gold doc 9 used military in every sentence and doc 8 used organization for 天文台"},
  {"op": "modify", "old": "  - 地球/火星 → `planet`; 中东 → `world-region`; 欧洲/亚洲 → `continent`; 香港 → `country-region`; 大 曼彻斯特 → `local-region`; districts → `city-district`; 伊斯兰国 → `country`; Twitter → `cultural-artifact`.", "new": "  - 地球/火星 → `planet`; 中东 → `world-region`; 欧洲/亚洲 → `continent`; 香港 and 深圳 → `city` (gold doc 8); 大 曼彻斯特 → `local-region`; districts → `city-district`; 伊斯兰国 → `country`; Twitter → `cultural-artifact`.", "why": "Gold doc 8 typed 香港 as city in every sentence"},
  {"op": "add", "new": "- 尽管 X standing alone, with no 但 after it (Y ， 尽管 X) → `(Y :concession X)` or `(have-concession-91 :ARG1 Y :ARG2 X)`, not but-91 (gold doc 9 s10, s11).", "why": "Both runs wrote but-91 for a trailing 尽管 clause"},
  {"op": "add", "new": "- Recorded words from news gold: 水浸 → `(浸-01 :ARG2 (水))`; 超过 N → `(超过-01 :ARG1 N)`, not 逾-01; 无需 上班 → `(上班-01 :polarity -)`; 不战而降 → `不战而降-01` (one predicate); 降 暴雨 → `(降-01 :ARG1 (暴雨))`; 开始 + V → `(V :ARG1-of (开始-01))`, with V as the main event.", "why": "Both runs missed each of these in docs 8 and 9"},
  {"op": "modify", "old": "- **因/因为/由于 X ，Y and 受 X 影响 而 Y → `(Y … :cause X)` on the result event**, not have-reason-91 (gold doc 5 s5 and s6, doc 6 s10). 他们 因此 来到 → `:reason (thing :refer-person 3rd :refer-number singular)`.", "new": "- **因/因为/由于 X ，Y and 受 X 影响 (而) Y → `(Y … :cause X)` on the result event**, never `:reason` and not have-reason-91 (gold doc 5 s5 and s6, doc 6 s10, doc 8 s2: 受 风暴 影响 ， 降 暴雨 → `(降-01 … :cause (影响-01 …))`). 他们 因此 来到 → `:reason (thing :refer-person 3rd :refer-number singular)`.", "why": "Both runs again wrote :reason for 受…影响 in doc 8 s2"},
  {"op": "add", "new": "- Weekday and part of day go into one date-entity: 星期五 下午 → `(date-entity :weekday (星期五) :dayperiod (下午))`; 清晨 五时半 → `(date-entity :dayperiod (清晨) :time (05h30m))`. Gold doc 8 wrote clock times as `23h44m`, `00h15m`, `07h00m`.", "why": "Run 1 nested :temporal nodes; gold doc 8 used date-entity with weekday, dayperiod and time"},
  {"op": "modify", "old": "  - Firsts → `:ord (ordinal-entity :value 1)`, with `:unit (次/名/部/个)` when written.", "new": "  - Firsts → `:ord (ordinal-entity :value 1)`, with `:unit (次/名/部/个)` when written; 首次 V → `(V :ord (ordinal-entity :value 1 :unit (次)))`, never `:temporal (首次)`.", "why": "Run 1 wrote :temporal 首次 in doc 8 s6"}
]
```