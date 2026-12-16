## Errors

- **Nodes with no variable.** This is still the largest single loss. Run 2 of all three documents, and run 1 of document 5, wrote bare nodes:
  - structure nodes: `(and`, `(or`, `(but-91`, `(consecutive`, `(have-reason-91`, `(exist-91`, `(multi-sentence`;
  - leaves: `:dayperiod (上午)`, `:mod (逆冲)`, `:unit (度)`, `(下 :op1 …)`, `(台 :mod (全))`.

  Every triple attached to these scored as None. Run 2 of document 6 also wrote variables that don't follow the `s` + sentence-number form (`c4`, `c6`, `c7`, `c10`), so its coref triples on them didn't match.
- **Wrong role for causes.** Both runs used have-reason-91 or :reason for physical causes: 因 地震 发生 时…停驶 and 受 地震 影响 而 封闭. The gold put `:cause` on the main event. The guidelines agree: :cause is what brings an event about, :reason is a motive or justification. The notes' "never :cause" is wrong here.
- **有 meaning "some".** For 有 学校 强制… / 有 学生 发 视频 / 有 校 提供 / 有 家长 投诉, both runs built exist-91 or dropped 有. The gold wrote `:quant (有)` on the noun (学校, 学生, 家长).
- **随着 X.** The runs used have-reason-91, consecutive or a bare :temporal. The gold wrote `:temporal (随着 :op1 X)`.
- **例如 opening a sentence.** The runs wrote `:mod (例如)`. The gold wrote `(have-example-91 :ARG2 main-event)`.
- **Quantity words replaced.** Run 2 turned 多 栋, 大批 and 许多 into `:quant (很多)` because the note maps several words to 很多. The gold keeps each word as written: 许多, 多家, 部分, and 多所 学校 → :quant (多) :unit (所).
- **万元 multiplied out.** For 5.6 万元 the runs wrote 56000 with unit 元. The gold kept `:quant 5.6 :unit (万元)`, because 万元 is one token.
- **Too much :quote.** Run 2 of document 7 put :quote on every event under 指出 / 建议 / 强调 / 提醒 / 呼吁. Run 1 of document 5 did the same on the events of a quoted statement (sentence 10). The gold used :quote almost nowhere: only once in document 6, on directly quoted speech. These triples are pure precision loss.
- **Aspect of rules and policies.** For general rules such as 要求 学校 不能 强迫…, 允许 神父 祝福 and 不 强制 校服, the runs wrote performance or state. The gold wrote habitual.
- **One-off or inconsistent gold, not acted on:**
  - full place-name strings (花莲 县 秀林 乡 和平 村 as one name);
  - `person` instead of individual-person in document 6;
  - contrast-91 in document 6;
  - :ARG1 victims for 罹难 / 受伤, where PropBank gives ARG0, so the notes stay as they are.

## Edits

```json
[
{"op": "modify", "old": "  - Cause: 因 / 因为 / 所以 → (have-reason-91 :ARG1 result :ARG2 cause), or :reason on the main event (never :cause).", "new": "  - Cause: a physical cause that brings the event about (因 地震…停驶, 受 地震 影响 而 封闭) → :cause on the main event: (封闭-01 :cause (影响-01 :ARG0 (地震))). A motive or justification (因为 + a reason someone acts) → :reason or (have-reason-91 :ARG1 result :ARG2 cause).", "why": "Gold used :cause twice in doc 5, and the guidelines separate :cause (what brings an event about) from :reason (motive); the old note forbade :cause"},
{"op": "add", "new": "- 有 before a subject noun meaning 'some' (有 学校 强制…, 有 学生 发 视频, 有 家长 投诉) → :quant (有) on that noun: (学校 :quant (有)). No exist-91 and no have-91 here.", "why": "Both runs built exist-91 or dropped 有 for 有 + N; gold wrote :quant 有 four times in doc 7"},
{"op": "add", "new": "- 随着 X (as X happens) → :temporal (随着 :op1 X) on the main event. A sentence opening with 例如 → (have-example-91 :ARG2 main-event) as the root, not :mod (例如).", "why": "Runs turned 随着 into have-reason-91 or consecutive, and 例如 into :mod; gold used 随着 :op1 and have-example-91"},
{"op": "modify", "old": "  - 很多 / 大量 / 不少 / 大部分 → :quant (很多). Never more-than or many.", "new": "  - Quantity words stay exactly as written: 很多 → :quant (很多), 许多 → :quant (许多), 多家 → :quant (多家), 部分 → :quant (部分); 多所 学校 → (学校 :quant (多) :unit (所)). Never replace one quantity word with another, never more-than, never many.", "why": "Run 2 rewrote 多/许多/大批 as 很多; gold keeps the token as written"},
{"op": "add", "new": "- A number before a unit token that contains 万 / 亿 stays as written: 5.6 万元 → (monetary-quantity :quant 5.6 :unit (万元)). Multiply out only when 万 is a separate token from the unit.", "why": "Runs wrote 56000 元; gold kept 5.6 万元 twice in doc 5"},
{"op": "modify", "old": "- Reported speech: the content of 表示 / 称 / 声称 / 说 / 宣布 is :ARG1 of the reporting verb, nested inside it. In news documents, events inside the content also carry `:quote <reporting event>`.", "new": "- Reported speech: the content of 表示 / 称 / 声称 / 说 / 宣布 is :ARG1 of the reporting verb, nested inside it. Write :quote only on the main event of a direct quotation in “ ”, and only rarely. Never put :quote on events under 指出 / 建议 / 强调 / 提醒 / 呼吁 / 要求, and never on every embedded event.", "why": "Run 2 put :quote on every embedded event in doc 7; gold used :quote once in three documents"},
{"op": "add", "new": "- Rules, policies and general requirements (学校 不能 强迫 学生…, 不 强制 校服, 神父 可以 被 允许 祝福…, 重视 安全): the regulated events get :aspect habitual, not performance or state. The single act of announcing or issuing them (表示, 发出, 宣布) stays performance.", "why": "Gold marked rule content habitual throughout docs 6 and 7; runs used performance or state"},
{"op": "modify", "old": "- EVERY node needs its own variable, leaves included: `:unit (s1u / 美元)`, `(s2a / and …)`, `:name (s3n / name :op1 \"阿耀\")`, `:mod (s5z / 这)`. A node written as `(美元)` or `(and` with no variable scores as nothing, and so does every triple attached to it. In practice this lost more points than any label error.", "new": "- EVERY node needs its own variable, leaves included: `:unit (s1u / 美元)`, `(s2a / and …)`, `:name (s3n / name :op1 \"阿耀\")`, `:mod (s5z / 这)`. A node written as `(美元)` or `(and` with no variable scores as nothing, and so does every triple attached to it. This still lost more points than anything else. The forms seen bare in practice were `(and`, `(or`, `(but-91`, `(consecutive`, `(have-reason-91`, `(exist-91`, `(multi-sentence`, `:dayperiod (上午)`, `(下 :op1 …)` and `:mod (逆冲)`. Before finishing, check that every `(` is followed by `s<number><letters> /`. Variables are always s + sentence number + letters: never `c4` or `x1`.", "why": "Run 2 of all three documents and run 1 of doc 5 still wrote bare nodes; run 2 of doc 6 used c4/c6 variables"}
]
```