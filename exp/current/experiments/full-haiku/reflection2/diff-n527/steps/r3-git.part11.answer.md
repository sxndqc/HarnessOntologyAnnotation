## Errors

- **Run 2 wrote no graphs at all.** It answered with a plan to "redo the work in smaller pieces" and asked whether to begin. Every sentence and every document-level triple was lost. The notes forbid apologies and partial output, but they never say that the whole answer must come in one reply and that the annotator must never ask permission or offer a plan.
- **Run 1 again lost whole sentences to malformed nodes.**
  - `?` roles: `:place-of?`, `:ARG0-of?`, `:ARG2-of?`, `:ARG1-of?`, `:ARG3?`, `:mod?`, `:temporal-of?`, and `单线-00?`.
  - Bare leaves: `:quant (很多)`, `:quant (大量)`, `:quant (逾)`, `:quant (不少)`, `:ord (ordinal-entity`.
  - A two-token concept, `(s49q / 日暮 岛)`, which cost all of sentence 49.
  - Undefined or ill-formed variables: `s51c`, and `s80ordinal-entity`.
- **"X 即 V" game descriptions (s60–s73).** The gold makes each of these an identity-91 root: `:ARG1 (游戏 :topic 足球)`, `:ARG2 V`. Run 1 made V the root and added a 玩家 ARG0 that the text does not have. The notes have a general "X 即 verb" line, but run 1 did not apply it.
- **Doc 18 points that the notes already cover but run 1 ignored:**
  - 二人 should be `(人 :quant 2)`; run 1 wrote a plural person.
  - X 等人 should be `(人 :ARG2-of include-91 …)`; run 1 wrote `(and X 等人)`.
  - 掌权者 should be `(者 :ARG0-of 掌权-01)`.
  - 最高 should go through have-degree-91.
  - 销量 不错 should be 不错-01; run 1 wrote 销量-00.
  - 逾 should be 逾-01.
  - 截至 is a plain node, not 截至-01.
  - 进行 should be 进行-04 with an ARG0.
  - 若 should be have-condition-91 as the root.
  - 当 is not a node.
- **他们 因此 来到 X ， 与 Y 连手 破案.** The gold writes and, with `:reason (thing)` on 来到-01 and `(破案-01 :ARG0 (and 他们 Y) :manner (连手))`. Run 1 wrote `:cause (因此)` and a 连手-01 purpose.
- **"此 游戏 有 两个 结局" and "事件 有 两个 犯人".** The gold uses exist-91 for both. Run 1 wrote 有-03 and have-91. The notes' "有 with a whole or object as subject → have-91" line misled it here.
- **但 / 但是 … 却 sentences (37, 43, 46).** The gold keeps a one-argument but-91. Run 1 dropped but-91 and wrote only `:mod 却`.
- **来到-01 takes ARG1 for the destination (PropBank).** Run 1 wrote `:goal`.
- **合作 + V.** The gold writes `(合作-01 :ARG0 人 :ARG1 V)`. Run 1 dropped 合作.
- **Document level.** Run 1 again wrote temporal and modal triples only for each sentence's root, often an and / but-91 node. The notes already cover this.

## Edits

```json
[
{"op": "add", "new": "- ANSWER IN ONE REPLY, ALWAYS. Run 2 of t0007 (82 sentences) wrote no graph at all: it replied with a plan to 'do sentences 1–20 in the next reply' and asked whether to start, and scored zero. Never offer a plan, never split the work across replies, never ask for permission or confirmation, never say the document is too long. Start at once with `# ::snt 1` and write every sentence down to the last one, then the document block. If the document is long, make the graphs SIMPLER (main predicate + arguments), never fewer.", "why": "Run 2 of t0007 produced only a plan and lost everything"},
{"op": "add", "new": "- Game-mechanics definitions 'N 即 V …' / 'N 是 V' (足球 游戏 即 控制 柯南 …; 笔记 调查 即 检查 物品 并 填写 答案; 3D 调查 即以 … 显示 证物 ， 让 玩家 …) → (identity-91 :ARG1 (游戏 :topic (足球)) :ARG2 (控制-01 …) :aspect state) as the ROOT, with the embedded events as performance. Add no 玩家 ARG0 that the text does not write. 锁 解除 游戏 → (游戏 :topic (解除-01 :ARG1 (锁))); 俯视图 调查 → (调查 :instrument (俯视图)).", "why": "Run 1 made V the root in s60–s73 and invented a 玩家 ARG0"},
{"op": "add", "new": "- 他们 因此 来到 X ， 与 Y 连手 破案 → (and :op1 (来到-01 :ARG0 他们 :ARG1 X :reason (thing :refer-number singular :refer-person 3rd)) :op2 (破案-01 :ARG0 (and :op1 他们 :op2 Y) :manner (连手))). 来到-01 / 回到-01 / 带到-01 take the destination as ARG1 / ARG2, never :goal. X 合作 V → (合作-01 :ARG0 X :ARG1 V :aspect state). Never :cause (因此).", "why": "Run 1 wrote :cause 因此, a 连手-01 purpose and :goal; it dropped 合作"},
{"op": "modify", "old": "- have-91 takes only :ARG1 (possessor) and :ARG2 (possessum); never :possessor / :possessum inside it. 事件 有 两个 犯人 (an event has culprits) → (exist-91 :ARG1 (事件) :ARG2 (犯人 :quant 2 :unit (个))).", "new": "- have-91 takes only :ARG1 (possessor) and :ARG2 (possessum); never :possessor / :possessum inside it. A game, event or work that 有 parts / outcomes / members → exist-91, not have-91 or 有-03: 事件 有 两个 犯人 → (exist-91 :ARG1 (事件) :ARG2 (犯人 :quant 2 :unit (个))); 此 游戏 有 两个 结局 ， 分别 是 A 和 B → (exist-91 :ARG1 (游戏 :mod (此)) :ARG2 (结局 :quant 2 :unit (个) :ARG1-of (identity-91 :ARG2 (and A B) :mod (分别-01)))).", "why": "Run 1 wrote 有-03 and have-91 where the t0007 gold has exist-91"},
{"op": "add", "new": "- A sentence opening with 但 / 但是 / 可是 keeps its one-argument but-91 even when it also has 却 (但 日冲 龙平 却 带走 了 X → (but-91 :ARG1 (带走-01 …))). Never drop the but-91 and keep only :mod (却).", "why": "Run 1 dropped but-91 in s37, s43 and s46"},
{"op": "add", "new": "- Last check before answering, seen again in t0007 run 1: no `?` anywhere (it wrote :place-of?, :ARG0-of?, :ARG2-of?, :ARG3?, 单线-00?); every :quant word is a node with a variable (:quant (s6q / 很多), (s38q / 大量), (s69q / 不少)); a re-entered node is a bare variable; no concept has a space ((s49q / 日暮 岛) lost sentence 49: a place is (island :name (name :op1 \"日暮\" :op2 \"岛\"))); no variable has a concept glued to it (s80ordinal-entity, s51x大部分). 逾 N → (逾-01 :ARG1 (游戏 :quant N …)), never :quant (逾).", "why": "Run 1 of t0007 lost several sentences to these malformed forms"}
]
```