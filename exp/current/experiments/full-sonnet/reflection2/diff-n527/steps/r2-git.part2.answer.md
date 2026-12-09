## Errors

- **Office titles.** Both runs wrote identity-91 for office titles (教宗, 立法委员, 县长, 部长, 主任, 主席), because the note on apposition says every title goes through identity-91. The gold used `have-org-role-91 :ARG3 title` in doc 5 (s9, s12) and doc 6 (s1, s3, s5, s8).
- **梵蒂冈.** Both runs typed it as government-organization in every sentence. The gold used `country`.
- **因 / 受 X 影响 而 / 因为.** Both runs wrote have-reason-91 at the top or `:reason`. The gold put `:cause X` on the result event three times (doc 5 s5 and s6, doc 6 s10). The guidelines map causal relations to `:cause`.
- **随着 X.** Both runs wrote an `and` clause or `:reason`. The gold wrote `:temporal (随着 :op1 X)` (doc 7 s1, s3).
- **在 某些 / 各种 情况 下.** Both runs wrote `:place`/`:temporal (下 :op1 情况)`. The gold wrote `:condition (情况 …)` (doc 6 s3, s4).
- **有 + noun meaning "some"** (有 学校, 有 学生, 有 家长). Run 1 dropped it. The gold wrote `:quant (有)` on the noun (doc 7 s2, s5, s6).
- **强制 要求.** Run 1 made 强制-01 the predicate. The gold used `要求 … :manner/:mod (强制)` (doc 7 s8, s9, s12).
- **Aspect of rules and policies.** Requirements, permissions and prohibitions about a recurring practice (强迫, 重视, 要求 不 强制, 允许 祝福) are habitual in the gold. The runs used performance or state.
- **Modal conceivers.** Both runs made speakers, documents or governing events the conceivers, with `:unspecified` or `:neutral-affirmative`. In docs 5, 6 and 7 the gold attaches almost every event, reported content included, directly to `author` (full-affirmative, or full-negative when negated).
- **Sentence-initial 例如.** Runs wrote `implicit-argument :example` or `:example-of`. The gold wrote `(have-example-91 :ARG2 clause)`.
- **Senses and roles.** Both runs wrote 发生-01 with the event as ARG0; the gold uses ARG1. 罹难 and 受伤 take the victims as ARG1 in the gold. The gold also used 贴出-01, 呼吁-01, 批准-02 and 视-01, and 失联 has no PropBank entry.
- **Earthquake magnitudes.** The runs wrote `级 :quant` or 规模 达-01. The gold used `seismic-quantity`.
- **Bare heading noun.** Run 2 wrote 争议-01 for the one-word heading 争议 ：. The gold wrote the bare noun.
- **One-off errors.** Run 2 coref-linked a node to itself, put `:quote` on the reporting event itself, and left a dangling variable. Run 1 wrote the type `village`. The notes already forbid all of these.

## Edits

```json
[
  {"op": "modify", "old": "  - **A title or description in apposition always goes through identity-91**, never `:mod`. Both runs again wrote `:mod 真凶`, `:mod 掌权者`, `:mod 记者`, `:mod 刑事`.", "new": "  - **A descriptive title in apposition (真凶, 刑事, 记者, 歌手, 领袖) goes through identity-91**, never `:mod`. Office titles are different: 教宗, 委员, 县长, 部长, 主任, 主席 and 总统 take have-org-role-91 (see Organization roles), not identity-91.", "why": "Gold used have-org-role-91 for 教宗, 立法委员, 县长, 部长 and 主任 in docs 5 and 6; the runs used identity-91"},
  {"op": "modify", "old": "- **Organization roles: `have-org-role-91` written as `:ARG1-of` on the holder.**", "new": "- **Organization roles and office titles: `have-org-role-91` written as `:ARG1-of` on the holder, the title as `:ARG3`.** 天主教 教宗 方济各 → `(… :ARG1-of (have-org-role-91 :ARG2 (religious-organization :name …) :ARG3 (教宗)))`. Leave out :ARG2 when no organization is written.", "why": "Gold docs 5 and 6 used this for every office title"},
  {"op": "add", "new": "- 梵蒂冈 → `(country :name (name :op1 \"梵蒂冈\"))`, never government-organization.", "why": "Gold used country in every sentence of doc 6; both runs used government-organization"},
  {"op": "modify", "old": "  - **因/因为/由于/因此 as a link between two clauses → `(have-reason-91 :ARG1 result :ARG2 reason)` at the top.** 他们 因此 来到 → `:reason (thing :refer-person 3rd :refer-number singular)`.", "new": "  - **因/因为/由于 X ，Y and 受 X 影响 而 Y → `(Y … :cause X)` on the result event**, not have-reason-91 (gold doc 5 s5 and s6, doc 6 s10). 他们 因此 来到 → `:reason (thing :refer-person 3rd :refer-number singular)`.", "why": "Gold used :cause three times for 因, 受…影响而 and 因为; the guidelines map causal relations to :cause"},
  {"op": "add", "new": "- 随着 X ，Y → `(Y :temporal (随着 :op1 X))`, not and and not :reason. 在 某些/各种 情况 下 → `:condition (情况 :mod (某些))`, not `(下 :op1 情况)`.", "why": "Gold doc 7 s1 and s3 (随着) and doc 6 s3 and s4 (情况 下)"},
  {"op": "add", "new": "- 有 + noun meaning 'some' (有 学校 强制…, 有 学生 发 视频, 有 家长 投诉) → `(学校 :quant (有))`. Never drop it and never make it exist-91.", "why": "Gold doc 7 s2, s5 and s6"},
  {"op": "add", "new": "- 强制 要求 X → `(要求-0N … :manner (强制))`; 不 强制 要求 → the same with `:polarity -`. Use 强制-01 only when 强制 stands alone as the verb (学校 强制 学生 穿 校服).", "why": "Gold doc 7 s8, s9 and s12 made 要求 the predicate; run 1 used 强制-01"},
  {"op": "add", "new": "- Aspect of rules and policies: what a school, church or authority requires, allows, forbids or should do as a standing practice (要求 不 强迫, 重视 安全, 允许 神父 祝福, 习惯 强制) → `habitual`, not performance or state. The act of announcing or issuing it (表示, 发出 提醒, 宣布) stays performance.", "why": "Gold docs 6 and 7 marked these habitual; the runs used performance or state"},
  {"op": "modify", "old": "  - Content of a quoted speaker: `(author :full-affirmative speaker)` plus `(speaker :full-affirmative content-event)`.", "new": "  - Content of a quoted speaker: in news text (docs 5, 6 and 7 of the practice) the gold attaches the content events directly to the author: `(author :full-affirmative content-event)`, `(author :full-negative negated-content)`. This holds even under 表示, 称, 提醒, 要求 and 禁止. Do not make speakers, documents or reporting events conceivers there.", "why": "In three docs the gold attached every event to author; both runs used speaker and event conceivers"},
  {"op": "modify", "old": "    - 比如 X → `(implicit-argument :example X)`.", "new": "    - 比如 X → `(implicit-argument :example X)`. A sentence-initial 例如 ，clause → `(have-example-91 :ARG2 clause)`.", "why": "Gold doc 6 s13 used have-example-91; the runs wrote implicit-argument or :example-of"},
  {"op": "add", "new": "- Senses from the news gold: 发生-01 takes the event as :ARG1 (地震 发生 → `(发生-01 :ARG1 地震)`). The victims of 罹难-01 and 受伤-01 are :ARG1. Also 贴出-01 (one token, 贴 出), 呼吁-01, 批准-02 and 视-01 (视 X 为 Y). 失联 has no entry → 失联-00.", "why": "Both runs used ARG0 for 发生, 罹难 and 受伤 and guessed other senses in docs 5, 6 and 7"},
  {"op": "add", "new": "- Earthquake magnitude → `(seismic-quantity :quant 7.2 :unit (级))`; 7.0 以上 的 地震 → `(地震 :mod (seismic-quantity :quant 7.0 :scale (以上)))`. A one-word heading such as 争议 ： is the bare noun `(争议)`, not an event.", "why": "Gold doc 5 s2, s7 and s8"}
]
```