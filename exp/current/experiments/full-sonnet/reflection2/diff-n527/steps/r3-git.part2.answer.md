## Errors
- **Words not in the text.** In zh-t0015 s1, run 1 wrote 跌-01 and run 2 wrote 下降-02 for 气温 急骤 至 3.3 度. Neither verb is in the sentence. The gold uses the words that are written: `急骤-01` and `至-02`.
- **只能 split again.** Both runs wrote `:mod (只)` for 只能 in zh-t0014 s2, although the notes already say to keep 只能 whole. The rule is buried inside the degree point; it needs to be in the role-word list.
- **Senses chosen against the gold.**
  - 视 X 为 Y: both runs wrote 视-02 from the lookup. The gold and the notes use 视-01.
  - 同性 伴侣 结合 and 民事 结合: the runs followed the note and wrote 结合-02. The gold used 结合-01 with ARG1 the partners.
  - 半倒: one run wrote 半倒-00 and the other split it into 半 + 倒-01. The gold has 半倒-01.
  - 做好 and 做足: run 2 split them into 做-01 with `:mod` 好 or 足. The gold keeps 做好-01 as one predicate.
- **这 pointing back to a clause.** When 这 refers to a clause earlier in the same sentence, both runs created a new `thing` pronoun. The gold reuses the clause's own event variable (zh-t0014 s3: 允许-01 is the ARG0 of 具有). When 这 stands alone without such a clause, the gold writes a plain `(这)` node (s6, s11).
- **Counted occurrences.** For 共 发生 7 次 地震, both runs wrote `地震 :quant 7 :unit 次`. The gold puts the count on the event as `frequency-quantity`.
- **Party membership read as nationality.** Run 2 read 中国 国民党 籍 as a nationality, following the 籍 note. 党籍 means party membership, not nationality.
- **另外 at the start of a sentence.** Both runs followed the note and wrote `(and :op1 implicit-predicate …)`. The gold has no implicit-predicate, either for 另外 at the start of a sentence (zh-t0013 s5) or for 此外 inside one (zh-t0015 s12).
- **Format errors.**
  - A dangling variable: `w12dummy` in run 1.
  - Coref to itself: `(s10l :same-entity s10l)` in run 2.
  - Coref inside one sentence: `(s11c :same-entity s11c2)` in run 2, where one variable should have been reused.
- **News sentences chained.** Run 2 chained every news sentence with `:after` (zh-t0015). The note against this only mentions news about one incident.
- **全 台.** The runs wrote 全台 or `台 :mod 全`. The gold, in both s3 and s4, has `(region :name (name "全" "台"))`.
- **宜.** 宜 is a modal predicate with its own PropBank entry (宜-01), and the gold keeps it as a node. The runs dropped it.

## Edits
```json
[
{"op":"add","new":"- Never replace the written words with a verb that is not in the sentence. 气温 急骤 至 3.3 度 → `(急骤-01 :ARG1 (气温 :ARG1-of (至-02 :ARG2 (度 :quant 3.3))))`, never 跌-01 or 下降-02 (gold zh-t0015 s1; both runs invented the verb).","why":"Both runs wrote 跌/下降 where the text has 急骤 至"},
{"op":"modify","old":"  - **Write these as `:mod (word)` on the event:** 也, 亦, 已/已经, 曾, 均, 都, 仍, 又, 还, 才, 就, 便, 却, 则, 更, 共, 并, 甚至, 不仅, 分别, 成功, 幸好, 重新, 再次, 主要, 只, 原本, 正好, 事实上.","new":"  - **Write these as `:mod (word)` on the event:** 也, 亦, 已/已经, 曾, 均, 都, 仍/仍然, 又, 还, 才, 就, 便, 却, 则, 更, 共, 并, 甚至, 不仅, 分别, 成功, 幸好, 重新, 再次, 主要, 只, 原本, 正好, 事实上, 同样, 一度. **只能 is one node, `:mod (只能)`**: 婚姻 只能 是 … → `:mod (只能)`, never `:mod (只)` (both runs did in zh-t0014 s2).","why":"Both runs again split 只能 into 只"},
{"op":"add","new":"- Gold senses that override the lookup: 视 X 为 Y → `视-01` (ARG0, ARG1 X, ARG2 Y), never 视-02. A union of partners (同性 伴侣 结合, 民事 结合) → `(结合-01 :ARG1 (伴侣 …))`; keep 结合-02 only for combining things into a result. 半倒 → `半倒-01` (ARG1 the building, like 倒塌-01), never 半 + 倒. 做好 → `做好-01` as one predicate, never `(做-01 :mod (好))`.","why":"Runs wrote 视-02, 结合-02, 半倒-00/倒-01, 做-01+好 against gold"},
{"op":"add","new":"- 这 referring to a clause earlier in the same sentence → reuse that clause's event variable: 神父 将 被 允许 …，这 对 … 具有 重要 意义 → `(允许-01 … :ARG0-of (具有-01 :ARG1 (意义 …)))` (gold zh-t0014 s3). A 这 with no such clause in the sentence → a plain `(这)` node, not `(thing :refer-person 3rd)` (gold s6, s11).","why":"Runs wrote a new thing pronoun where gold re-enters the event or writes (这)"},
{"op":"add","new":"- A number of occurrences of an event (共 发生 7 次 地震) → `(发生-01 :ARG1 (地震 …) :mod (frequency-quantity :quant 7 :unit (次)))`, not `:quant 7 :unit (次)` on the noun.","why":"Both runs put the count of occurrences on 地震"},
{"op":"modify","old":"- X 籍 / 国籍 (nationality of a person) → `(nationality :name …)`: 澳大利亚 籍 的 工作者 → `(工作者 :mod (nationality :name (name :op1 \"澳大利亚\")))`.","new":"- X 籍 / 国籍 (nationality of a person) → `(nationality :name …)`: 澳大利亚 籍 的 工作者 → `(工作者 :mod (nationality :name (name :op1 \"澳大利亚\")))`. But a party followed by 籍 (中国 国民党 籍 立法 委员 X) means party membership, not nationality: `(X :ARG1-of (have-org-role-91 :ARG2 (political-party :name (name \"国民党\")) :ARG3 (委员 :mod (立法))))`.","why":"Run 2 turned 国民党 籍 into a nationality"},
{"op":"modify","old":"    - 此外/另外/然后 → `(and :op1 (implicit-predicate) :op2 clause)`.","new":"    - 然后 opening a sentence → `(and :op1 (implicit-predicate) :op2 clause)`. 另外/此外 in news → no implicit-predicate: drop it at the start of a sentence (gold zh-t0013 s5), and inside a sentence join the two clauses with `(and :op1 X :op2 Y)` (gold zh-t0015 s12).","why":"Gold has no implicit-predicate for 另外/此外 in two news docs"},
{"op":"modify","old":"- Never relate a node to itself in `:coref` (both runs again wrote `(s7m :same-entity s7m)`). Check every coref triple: the two variables must differ and come from different sentences.","new":"- Never relate a node to itself in `:coref` (run 2 again wrote `(s10l :same-entity s10l)`). Check every coref triple: the two variables must differ and come from different sentences. A second mention inside the same sentence reuses the first variable. Before you finish, also check that every variable you use is defined; run 1 left a placeholder `w12dummy`.","why":"Self-coref, coref inside one sentence and a dangling variable recurred"},
{"op":"modify","old":"- In news reports of one incident (gold doc 17), do not chain sentences with `:after`. Anchor each sentence's main event as `(document-creation-time :before X)` and order the events inside the sentence.","new":"- In all news text (one incident or several reports, gold doc 17, zh-t0013, zh-t0015), do not chain sentences with `:after`. Anchor each sentence's main event as `(document-creation-time :before X)` and order the events inside the sentence.","why":"Run 2 chained the news sentences of zh-t0015"},
{"op":"add","new":"- 全 台 (all of Taiwan) → `(region :name (name :op1 \"全\" :op2 \"台\"))` (gold zh-t0013 s3, s4), never `(台 :mod (全))` or `(全台)`. 宜 + V (it is advisable to V) → its own node `(宜-01 :ARG1 (V …))`, like 须-01.","why":"Gold has a region name for 全台 and keeps 宜-01 as a node; the runs did neither"}
]
```