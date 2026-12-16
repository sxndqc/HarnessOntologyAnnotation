## Errors
- **Concepts without a variable (both runs, docs 3 and 4).** Run 2 wrote `:mod (也)`, `(include-91 ...)` and `(and ...)` with no variable. Run 1 of doc 4 wrote `:mod (只会)`, used `s5p` and `s6p` without defining them, made up a concept (`城大-time-ref`), and left stray closing parentheses. The evaluation reads all of these as "None", so whole subgraphs were lost.
- **Money on a noun written as a monetary-quantity modifier (both runs, docs 1 and 2).** 3 美元 金币 and 3 美分 硬币 came out as `:mod (monetary-quantity ...)`. The gold puts `:quant 3 :unit (美元)` directly on the noun.
- **Prices written as separate clauses (both runs, doc 2).** 定价 3,499 美元 and 价格 为 3,499 美元 became a separate `and`-clause with 定价-01 or 为-01. The gold attaches the price to the product with `have-value-91`.
- **Positional nouns made into arguments (both runs, docs 1 and 2).** 正面, 背面, 周围 and 中间 became the argument, as in 刻有 ARG1 正面 and 有-03 ARG0 正面. The gold puts the object itself in the argument slot and the positional noun under `:place`. For X 的 正面 有 Y it writes `have-91`.
- **Wrong sense of 授权 (run 1).** It used 授权-02 with ARG2 the action. PropBank and the gold have 授权-01, with ARG1 the thing authorized.
- **Wrong sense of 要求 (both runs).** The annotator followed the note and wrote 要求-02 with ARG2 the predicate. The gold uses 要求-01 with ARG1 the requested action.
- **Separator "·" written as name ops (run 2).** It wrote 詹姆斯 · 巴顿 · 朗埃克 as five ops. The gold has three name words.
- **Model name plus head noun (both runs).** For M2 处理器, R1 处理器 and Mac 电脑 the annotator put the head noun as the concept with a `:name` or `:mod`. The gold uses `product` and puts the head noun inside the name.
- **国会 left as a plain noun (both runs).** The annotator wrote 国会 and 联邦 国会 as plain nouns. The gold writes them as `government-organization` with a name.
- **X 是 为了 Y not written as a copula (both runs, doc 5).** The gold writes identity-91 with ARG1 X and `:purpose` Y.

## Edits
```json
[
  {"op": "add", "new": "- EVERY node is `(variable / concept)`. `:mod (也)`, `:quant (部分)`, `:unit (种)`, `(include-91 :ARG1 ...)` and `(and :op1 ...)` with no variable were all lost in the last runs: write `:mod (s2y / 也)` and `(s9i / include-91 ...)`. Define each variable in its own sentence before you reuse it, never invent concepts (such as `城大-time-ref`), and check that the parentheses balance.", "why": "graphs lost to nodes without variables, undefined variables and stray parentheses"},
  {"op": "modify", "old": "- Quantities: put `:quant` and `:unit` directly on the noun, with the classifier as written. Never drop the classifier.", "new": "- Quantities: put `:quant` and `:unit` directly on the noun, with the classifier as written. Never drop the classifier. Money words used as units go the same way: 3 美元 金币 → (金币 :quant 3 :unit (美元)), 3 美分 邮票 → (邮票 :quant 3 :unit (美分)). Never write `:mod (monetary-quantity ...)` on a noun.", "why": "both runs wrapped coin denominations in a monetary-quantity modifier"},
  {"op": "add", "new": "- Prices of a product: X ， 定价 N 美元 and X ... 价格 为 N 美元 → (X :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant N :unit (美元)))). Do not write a separate `and`-clause with 定价-01 or 为-01.", "why": "gold attaches the price with have-value-91"},
  {"op": "add", "new": "- Positional nouns (正面, 背面, 周围, 中间, 下方) give the place, not the argument: 硬币 正面 刻有 Y → (刻有-01 :ARG1 (硬币) :ARG2 Y :place (正面)). X 的 正面 有 Y and 周围 有 Y → (have-91 :ARG1 X :ARG2 Y :place (正面)).", "why": "runs made 正面 and 周围 the argument"},
  {"op": "modify", "old": "  - 要求-01 has ARG1 the thing asked for. 要求-02 has ARG1 the askee and ARG2 the predicate.", "new": "  - 要求 X 做 Y → 要求-01 :ARG0 asker :ARG1 (the requested action, with X as its ARG0). 授权 发行 X → (授权-01 :ARG0 authorizer :ARG1 (发行-01 :ARG1 X)). Do not use 要求-02 or 授权-02.", "why": "gold uses 要求-01 and 授权-01 with ARG1 the action"},
  {"op": "add", "new": "- Never write the separator · or other punctuation as a name op: 詹姆斯 · 巴顿 · 朗埃克 → (name :op1 \"詹姆斯\" :op2 \"巴顿\" :op3 \"朗埃克\"). A model name with its head noun is a product: M2 处理器 → (product :name (name :op1 \"M2\" :op2 \"处理器\")), Mac 电脑 → (product :name (name :op1 \"Mac\" :op2 \"电脑\")).", "why": "run 2 wrote · as name ops; both runs left the head noun outside product names"},
  {"op": "add", "new": "- Legislatures and state bodies are named: 国会 → (government-organization :name (name :op1 \"国会\")), 联邦 国会 → name ops \"联邦\" \"国会\", 美国 铸币局 → (government-organization :name (name :op1 \"铸币局\")) with the country as `:possessor`.", "why": "gold treats 国会 and 铸币局 as named government-organizations"},
  {"op": "add", "new": "- X 是 为了 Y → (identity-91 :ARG1 X :purpose Y).", "why": "gold sentence 5 of doc 1; the annotator wrote the purpose straight on the noun"}
]
```