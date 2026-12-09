## Errors

- **Prices.** Both runs added a separate clause for 定价 X 美元 (`and` + 定价-01/-02) and wrote 价格 为 X as identity-91. The gold puts the price on the product: `:ARG1-of (have-value-91 :ARG2 (monetary-quantity …))` (doc 2, s1 and s6).
- **Coin values.** In run 2, "3 美元 金币" became `(金币 :mod (monetary-quantity …))`. The gold writes `(金币 :quant 3 :unit (美元))` (doc 1, s4 and s9).
- **Government bodies.** Both runs wrote 国会 and 中国 政府 as plain nouns. The gold makes them named `government-organization`, with the country as `:mod` (doc 1, s3, s4, s9; doc 3, s1, s2, s9).
- **维基 新闻.** It was written as `organization` or `company`. The gold has `newspaper "维基" "新闻"` (doc 3 and doc 4). Holidays (圣诞, 元旦) are `festival` in the gold.
- **Product names.** In "Mac 电脑" and "M2 处理器" the gold includes the generic head in the name (`"Mac" "电脑"`). Both runs made the head a separate node with the name as `:mod`.
- **在 + event + 上.** For 在 X 活动 上 and 在 大会 上, both runs wrote `(上 :op1 X)`, following the notes. The gold writes `:place (活动)` directly when X is an event or meeting (doc 2, s2 and s9).
- **"Part of object 有 Y".** For 硬币 周围 有 花环, 头盔 的 正面 有 荧幕 and 这种 硬币 存在 多种 版本, both runs used exist-91 with the part as ARG1, or 存在-01. The gold uses have-91 (or 有-03): the object is ARG1, Y is ARG2 and the part is `:place`.
- **Descriptive present states.** For coin design, device features, customs and how rare something is, both runs wrote `document-creation-time :overlap`. The gold repeatedly uses `(present-reference :overlap X)`.
- **Light appositions.** 化名 after a name and 兼 维基人 went through identity-91. The gold uses `:mod`. The single token 首款 is `:mod (首款)` in the gold, not an ordinal.
- **One-off noise left alone.** Some gold choices conflict with earlier gold, so the notes are not changed for them: 要求-01 vs -02, 视-01, 下跌-01, but-91 with op vs ARG roles, `person` vs `individual-person`, and pronouns written as 他.

## Edits

```json
[
  {"op": "add", "new": "- Prices: 定价 X 美元 / 价格 为 X on a product → `(product … :ARG1-of (have-value-91 :ARG2 (monetary-quantity :quant X :unit (美元))))`, not a separate 定价 clause or identity-91 with 价格. 苹果 推出 装置 X ， 定价 3,499 美元 → one 推出-01 graph.", "why": "Both runs added an and-clause for 定价 and used identity-91 for 价格 为; gold used have-value-91 in doc 2, s1 and s6"},
  {"op": "add", "new": "- A coin or stamp named by its value: 3 美元 金币 → `(金币 :quant 3 :unit (美元))`; 3 美分 邮票 → `(邮票 :quant 3 :unit (美分))`. Never `:mod (monetary-quantity …)`.", "why": "Run 2 wrapped coin values in monetary-quantity; gold put quant and unit on the noun"},
  {"op": "add", "new": "- Government bodies are named entities even when written as common nouns: 国会 → `(government-organization :name (name :op1 \"国会\"))`; 联邦 国会 → `\"联邦\" \"国会\"`; 中国 政府 → `(government-organization :name (name :op1 \"政府\") :mod (country :name (name :op1 \"中国\")))`.", "why": "Both runs wrote plain 国会/政府; gold made them government-organization with a name in doc 1 and doc 3"},
  {"op": "add", "new": "- 维基 新闻 → `(newspaper :name (name :op1 \"维基\" :op2 \"新闻\"))`, never company or organization. Holidays 圣诞, 元旦 → `(festival :name …)`.", "why": "Runs wrote company or organization for Wikinews; gold used newspaper"},
  {"op": "add", "new": "- A generic head right after a product name is part of the name: Mac 电脑 → `(product :name (name :op1 \"Mac\" :op2 \"电脑\"))`; M2 处理器 → `\"M2\" \"处理器\"`.", "why": "Runs split off 电脑/处理器 as a head with the product as :mod"},
  {"op": "add", "new": "- 在 + event or meeting + 上/中 (在 活动 上, 在 开发商 大会 上) → `:place (活动)` directly, with no 上 node. Keep `(上 :op1 X)` for physical places.", "why": "Gold wrote :place 活动 and :place 大会 directly in doc 2, s2 and s9"},
  {"op": "add", "new": "- Part of an object 有 Y: 硬币 周围 有 花环 / 头盔 的 正面 有 荧幕 → `(have-91 :ARG1 (硬币) :ARG2 (花环) :place (周围))`, not exist-91 with the part as ARG1. 这种 硬币 存在 多种 版本 → `(have-91 :ARG1 硬币 :ARG2 版本)`.", "why": "Gold used have-91/有-03 with the object as ARG1 in doc 1 (s2, s10) and doc 2 (s3)"},
  {"op": "add", "new": "- In wiki and news descriptions of an object, a custom or a current fact (coin design, device features, regional customs, rarity), the gold anchors the state as `(present-reference :overlap X)`, not `(document-creation-time :overlap X)`.", "why": "Gold used present-reference repeatedly in docs 1, 2 and 3; both runs used the document creation time"},
  {"op": "add", "new": "- Light appositions take `:mod`: 阿耀 （ 化名 ） → `(… :mod (化名))`; 考生 兼 维基人 → `(考生 :mod (维基人))`. The single token 首款 → `:mod (首款)`, not an ordinal.", "why": "Runs used identity-91 for 化名/兼 and an ordinal for 首款; gold used :mod"}
]
```