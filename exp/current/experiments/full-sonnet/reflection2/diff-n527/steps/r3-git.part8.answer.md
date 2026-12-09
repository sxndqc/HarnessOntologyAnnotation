## Errors

- **《 》 in newspaper names.** The notes say the marks are never ops for newspapers. In zh-t0001 (a wiki article about a tabloid) the gold kept 《 and 》 as ops wherever the text writes them: 《 世界 新闻 周报 》, 《 大纪元 时报 》, 《 时代 商报 》, 《 东森 新闻 报 》, 《 文汇报 》. Both runs dropped them in about 20 sentences, so that note misled them here.
- **:quote.** The notes say never to write `:quote`. In zh-t0001 the gold puts `:quote <reporting event>` on every content event of 报导, 指, 表示, 称 and 形容 (s15, s16, s31, s34–s51). Neither run wrote any.
- **Cause and reason in wiki text.** Both runs wrote `:cause` for 由于/因为 (s5, s7, s29, s50, s51) and `consecutive` for 因而 (s48). The gold uses `:reason`/`have-reason-91` in this wiki text. In s7, 因为 X ，为 Y ，于是 Z is nested: have-reason-91 inside, have-purpose-91 under it.
- **Sentence-initial 不过.** When 不过 opens a sentence and links it to the previous one, the gold writes no but-91 (s10, s28). Both runs wrapped those sentences in but-91.
- **要 and 必须.** Run 1 turned 要 ("will") into 须-01 in s50; the gold drops 要. Run 1 also wrote 须-01 for the token 必须 in s25 and s26; the gold has 必须-01.
- **有.** Both runs wrote have-91 or exist-91 where the gold uses PropBank senses of 有:
  - 有 能力 is 有-06.
  - 看起来 有 这么 一回事 is 看-05 plus 有-04 (事 :unit 回).
  - "题材 有 A、B 等" is `:example` on 题材, with no 有 node.
- **Senses.** These senses were wrong or guessed: 当-02 (当 总统), 属-02, 怀-02, 拿-03, 送进-01, 跟进-02, 言-02 (所言). The gold has -00 for 注销, 背书, 加注 and 摄.
- **第一夫人.** Both runs wrote have-org-role-91. The gold has `have-rel-role-91 :ARG3 (第一夫人 :place country)`.
- **开始 in wiki text.** Both runs wrote `:ARG1-of 开始-01` in s28. The gold has 开始-01 as the head.
- **Repeated format errors in run 2:** a self-coref `(s43k :same-entity s43k)`, and invented roles `:poss` and `:part-of-and`.

## Edits

```json
[
{"op":"add","new":"- Exception for wiki articles about a newspaper or tabloid (gold zh-t0001): where the text writes 《 》 around a newspaper's name, the marks are ops: 《 世界 新闻 周报 》 → `(newspaper :name (name :op1 \"《\" :op2 \"世界\" :op3 \"新闻\" :op4 \"周报\" :op5 \"》\"))`; the same for 《 大纪元 时报 》, 《 时代 商报 》, 《 文汇报 》. A name written without the marks gets none (美国 世界 新闻 周报, 新浪网).","why":"Both runs dropped 《 》 in ~20 newspaper names in zh-t0001; gold kept them"},
{"op":"add","new":"- Exception to 'no :quote': in wiki articles that retell tabloid or hearsay stories (X 引用 报导 …, 被 指, 表示, 称, 形容; gold zh-t0001 s15-s51), every content event takes `:quote <the reporting event>` inside the graph, e.g. `(报导-01 :ARG1 (拍-01 … :quote 报导-01))`, `(指-02 :ARG1 (有-03 … :quote 指-02))`. The source entity is still the conceiver in the modal triples.","why":"Gold zh-t0001 uses :quote on all reported content; both runs wrote none"},
{"op":"add","new":"- In wiki articles (not news), 因为/由于/因而 X → `(have-reason-91 :ARG1 Y :ARG2 X)` or `(Y :reason X)`, never `:cause` and never consecutive (gold zh-t0001 s5, s29, s48, s50, s51). 因为 X ，为 Y ，于是 Z → `(have-reason-91 :ARG1 (have-purpose-91 :ARG1 Z :ARG2 Y) :ARG2 X)` (s7).","why":"Both runs wrote :cause/consecutive in wiki text"},
{"op":"add","new":"- 不过 opening a sentence and linking it to the previous sentence is dropped: no but-91 (gold zh-t0001 s10, s28). 不过/但 between two clauses inside one sentence stays but-91.","why":"Both runs wrapped sentences opening with 不过 in but-91"},
{"op":"add","new":"- 要 + V meaning 'will / is going to' (布什 要 把 夏威夷 卖 给 日本) is dropped, never 须-01. Outside show-rule texts the token 必须 is 必须-01, never 须-01 (gold zh-t0001 s25: `(必须-01 :ARG0 (新闻 …) :ARG1 (看-05 …))`).","why":"Run 1 turned 要 and 必须 into 须-01"},
{"op":"add","new":"- 有 senses from gold zh-t0001: 有 能力 → `(有-06 :ARG0 person :ARG1 (能力 :ARG1-of (identity-91 :ARG2 action)))`; 看起来 有 这么 一回事 → `(有-04 :ARG1 (事 :mod (这么) :unit (回) :quant 1) :manner (看-05 :ARG0 X))`; X 有 A、B、C 等 listing examples → `(X :example (and A B C (等)))` with no 有 node.","why":"Both runs wrote have-91/exist-91/identity-91 where gold uses 有-0N or :example"},
{"op":"add","new":"- Senses from gold zh-t0001: 当 总统 → 当-02 (ARG0 the holder, ARG1 the post); 属 自己 的 X → `(X :ARG0-of (属-02 :ARG1 owner))`; 怀 孩子 → 怀-02; 拿着 → 拿-03; 送 进 → 送进-01 (ARG1 the destination); 跟进 → 跟进-02; 据 X 所言 → `(言-02 :ARG0 X :ARG1 content)`. Write -00 for 注销, 背书, 加注 and 摄 (摄得) as in the gold.","why":"Runs guessed wrong senses for these verbs"},
{"op":"add","new":"- 美国 前 第一夫人 X → `(X :ARG1-of (have-rel-role-91 :ARG3 (第一夫人 :mod (前) :place (country \"美国\"))))`, not have-org-role-91.","why":"Both runs used have-org-role-91 for 第一夫人"},
{"op":"add","new":"- The 开始-head rule for non-news text also covers wiki articles about publications: 该刊 开始 加注 警语 → `(开始-01 :ARG0 (刊 …) :ARG1 (加注-00 :ARG1 (警语)))`, never `:ARG1-of (开始-01)` (gold zh-t0001 s28).","why":"Both runs wrote :ARG1-of 开始-01 in a wiki article"},
{"op":"add","new":"- Before finishing, search the output for `:poss`, `:part-of-and` and any coref triple whose two ends are the same variable; run 2 of zh-t0001 again wrote all three (`(s43k :same-entity s43k)`).","why":"Run 2 repeated invented roles and a self-coref"}
]
```