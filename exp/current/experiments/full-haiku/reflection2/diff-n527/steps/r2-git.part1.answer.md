## Errors
- Nodes written without a variable, e.g. `:unit (美元)`, `(and :op1 …)`, `(name :op1 "阿耀")` or `:mod (这种)`. This happened in both runs and in every document. Each such node scores as "None", so every triple attached to it is lost. Run 1 of doc 1 and run 2 of docs 2–4 lost dozens of triples this way.
- Thetic 有 written as exist-91, as the notes say. In three documents the gold used have-91 (or 有-03) instead:
  - "头盔 的 正面 有 荧幕" → (have-91 :ARG1 头盔 :ARG2 荧幕 :place 正面).
  - "在 民间 有 习俗" → (have-91 :ARG1 习俗 :place 民间).
- Prices (定价 X / 价格 为 X) written as 定价-01 or identity-91. The gold uses have-value-91 on the priced thing (doc 2, sentences 1 and 6).
- Venues written as (上 :op1 活动) for 在 活动 上 and 在 大会 上. The gold writes :place (活动) and drops 上.
- Modal and auxiliary words (只能, 无法, 要, 将, 不得不, 应当) were dropped or turned into polarity. The gold keeps them as :mod nodes.
- Single tokens were split or replaced:
  - 婚后 → 后 :op1 结婚; 此前 → 之前 or (前 :mod 此); 次年 → 年 后 …; 人们 → (人 :refer-number plural).
  - 刻有 → 刻-01; 头戴 → 戴-01; 称为 → 称-01.
- Demonstrative plus classifier written as one node, :mod (这种). The gold writes (N :mod (这) :unit (种)) and, for 这 一 举措, (举措 :mod (这) :quant 1).
- 银质 / 铜质 written as :mod. The gold uses :material.
- Government bodies (国会, 联邦 国会, 中国 政府, 铸币局) written as plain nouns. The gold writes them as government-organization with a :name.
- A sentence opening with 但 that has only one clause got but-91 with (implicit-predicate) or a lone :ARG2. In doc 3 sentence 7 the gold drops the but-91 and roots on the clause.
- 二度 was written as a node (二度, or 次 :quant 2). The gold writes :frequency 2.

## Edits
```json
[
{"op":"add","new":"- EVERY node needs its own variable, leaves included: `:unit (s1u / 美元)`, `(s2a / and …)`, `:name (s3n / name :op1 \"阿耀\")`, `:mod (s5z / 这)`. A node written as `(美元)` or `(and` with no variable scores as nothing, and so does every triple attached to it. In practice this lost more points than any label error.","why":"Nodes without variables scored as None in both runs of every document"},
{"op":"modify","old":"  - Thetic 有 → exist-91 (:ARG1 location or whole, :ARG2 theme): 此 游戏 有 两个 结局 → (exist-91 :ARG1 游戏 :ARG2 结局). Possessive 有 → have-91.","new":"  - 有 with a whole or object as subject → have-91: 头盔 的 正面 有 一面 荧幕 → (have-91 :ARG1 (头盔) :ARG2 (荧幕 …) :place (正面)). 在 PLACE 有 一种 习俗 → (have-91 :ARG1 (习俗 :quant 1 :unit (种)) :place (民间 …)). 刻有 → (刻有-01 :ARG1 coin :ARG2 image). Use exist-91 only for a bare location 'there is X at Y' with no owner.","why":"Gold used have-91, not exist-91, for 有 in three documents"},
{"op":"add","new":"- Prices: 定价 3,499 美元 / 价格 为 3,499 美元 → (thing :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant 3499 :unit (美元)))) on the priced thing, not 定价-01 and not identity-91.","why":"Gold used have-value-91 for prices twice"},
{"op":"add","new":"- Event venues: 在 活动 上 / 在 大会 上 → :place (活动) / :place (大会). Drop 上 here. Keep 上 / 中 / 下 with :op1 only for physical positions (海滩 上, 小屋 中).","why":"Gold dropped 上 after event venues"},
{"op":"add","new":"- Modal and auxiliary words stay as :mod nodes on their event: 只能 → :mod (只能), 无法 → :mod (无法), 要 → :mod (要), 将 → :mod (将), 不得不 → :mod (不得不), 应当 → :mod (应当). Never drop them and never turn them into :polarity.","why":"Gold kept modal words as :mod nodes; runs dropped them"},
{"op":"add","new":"- More single tokens that stay whole: 此前 → :temporal (此前); 婚后 → :temporal (婚后); 次年 → :temporal (次年); 今日 → :temporal (今日); 人们 → (人们); 两年 后 → (后 :op1 (两年)). Whole-word verbs: 刻有-01, 头戴-01, 称为-01, 配有-01, 重考-01. 二度 → :frequency 2.","why":"Runs split or replaced these tokens"},
{"op":"add","new":"- Demonstrative + classifier: 这种 金币 → (金币 :mod (这) :unit (种)). 这 一 举措 → (举措 :mod (这) :quant 1). Never :mod (这种). Material adjectives: 银质 硬币 → (硬币 :material (银质)); likewise 铜质.","why":"Gold split 这种 and used :material"},
{"op":"add","new":"- Government bodies are named entities: 国会 → (government-organization :name (name :op1 \"国会\")). 联邦 国会 → name \"联邦\" \"国会\". 中国 政府 → (government-organization :name (name :op1 \"政府\") :mod (country \"中国\")). 铸币局 → government-organization \"铸币局\".","why":"Gold wrote 国会, 政府 and 铸币局 as government-organization with a name"},
{"op":"modify","old":"  - 但 / 但是 / 可是 / 不过 / 然而 → `but-91` (:ARG1 first clause, :ARG2 the 但 clause). A sentence opening with 但 / 可是 → (but-91 :ARG1 …) or (but-91 :ARG2 …).","new":"  - 但 / 但是 / 可是 / 不过 / 然而 → `but-91` (:ARG1 first clause, :ARG2 the 但 clause). When a sentence opens with 但 and has only one clause, write no but-91: the clause is the root. Never write (implicit-predicate) as a filler argument.","why":"Gold dropped a sentence-initial 但 that had only one clause; implicit-predicate filler lost points"}
]
```