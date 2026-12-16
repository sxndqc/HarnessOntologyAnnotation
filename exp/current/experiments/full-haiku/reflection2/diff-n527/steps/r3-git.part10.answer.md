## Errors

- **Whole sentences lost to malformed graphs, in both runs again.** Run 1 left sentences 23, 26, 40, 42, 45–47, 50 and 54 empty. The causes were `?` roles (`:temporal-of?`, `:mod?`, `:location?`, `:ARG1-of? )`, `:place? )`), two-token concepts (`守夜 仪式`, `简易 爆炸装置`, `安全防护`), bare `(起)` and bare `(中东)`. Run 2 lost sentences 46, 49, 52 and 54. The causes were bare `(后 :op1 …)`, `(前夕 :op1 …)`, `(temporal-quantity …)`, `(当时)`, `(其后)`, `(此前)`, `(继续)`, `:mod (恐怖)` (bare on almost every sentence), a bare `(multi-sentence` root and a `Note:` paragraph inside sentence 15.
- **One line holding several sentences.** Lines 18 and 33 each contain several sentences ending in 。. Run 2 wrote `multi-sentence` for line 33. The gold wrote one graph rooted in `and` (line 33 under 称-02 / 报道-01).
- **Malformed document-level triples.** The runs wrote `(author :full-affirmative s31d :polarity -)`, `(author :full-affirmative s10a :polarity)` and `(s10a :overlap s10a)`.
- **Temporal triples chained across sentences in both runs** (s2→s3→s5→…→s60), although the notes forbid it. The gold gives nearly every sentence its own document-creation-time parent. The gold also used `(date-entity :overlap e)` for day dates (22 日, 5 月 23 日); the runs wrote `:contained`.
- **继续 V.** The gold made 继续-01 the head with V as ARG1 (清真寺 sentence, 不 继续 泄露 with `:polarity -` on 继续-01, 车站 继续 关闭). The runs wrote `:mod (继续)` or dropped it. The current notes say the news form puts the verb as head.
- **美方.** The gold wrote `(方 :mod (country "美"))`. The notes said "no 方 node".
- **英国 籍.** The gold wrote `(籍 :mod (country 英国))`, not nationality, and 中东 → world-region.
- **Sequences of news events.** The runs used `and` where the gold has `consecutive` (s14, s15, s34, s39, s40, s41).
- **Named-entity types and name spans.** The runs got these wrong:
  - 欧霸杯 决赛 and 英格兰 超级 联赛 should be `game`.
  - 欧洲 足球 协会 should be `sports-organization`.
  - 白厅 should be `government-organization`.
  - 荷兰 阿贾克斯 is one name with both tokens.
  - “ 危险 女人 ” 巡回 演唱会 is a `show` whose name keeps the quote marks and the head nouns.
  - 危险 尤物 世界 巡回 is an `event` with all four tokens.
  - 曼彻斯特 维多利亚站 is `(station "维多利亚站" :place (city "曼彻斯特"))`.
- **Senses and frames the runs got wrong:**
  - 确认 X 是 Y should be 确认-02 (ARG1, ARG2), with no 据 node and no identity-91.
  - 有 消息 指 should be 指-02.
  - 自杀 攻击 should be `(攻击-01 :manner (自杀-01))`.
  - 认为 X 有 嫌疑 should use exist-91.
  - 疑似 X 的 装置 should be `(装置 :ARG0-of (疑似-01 :ARG1 X))`.
  - 可能 and the content of 怀疑 should get neutral-affirmative.
  - 惹来 should be 惹来-01, one predicate.
  - 一家 酒店 should be `:quant 1 :unit (家)`.
  - 现场 观众 and 附近 酒店 should use `:place`.

## Edits

```json
[
{"op": "add", "new": "- t0002 lost whole sentences again. Run 1 lost them to `?` roles (`:temporal-of?`, `:mod?`, `:place? )`) and to two-token concepts (`守夜 仪式`, `简易 爆炸装置`, `安全防护`); run 2 lost them to bare `(后 :op1 …)`, `(前夕 :op1 …)`, `(temporal-quantity …)`, `:temporal (当时)`, `(其后)`, `(此前)`, `:mod (恐怖)`, a bare `(multi-sentence` and a `Note:` paragraph in a graph. Every adverb leaf needs its variable too: `:temporal (s15t / 当时)`, `:mod (s5m / 恐怖)`, `:temporal (s50q / 前夕 :op1 …)`.", "why": "Both t0002 runs lost about ten sentences each to these forms"},
{"op": "add", "new": "- One numbered line that holds several sentences (two or more 。) still gets ONE graph: join them with (and :op1 … :op2 …), or put them under the reporting verb (BBC 报道 称 ： “A 。 B 。 C” → (称-02 :ARG0 (报道-01 :ARG0 BBC) :ARG1 (and :op1 A :op2 B :op3 C))). Never multi-sentence for a single line.", "why": "Run 2 used a bare multi-sentence for line 33; the gold used and"},
{"op": "add", "new": "- A document-level triple is exactly (A :relation B): three items, nothing more. Never `(author :full-affirmative s31d :polarity -)`. For a negated event, write (author :full-negative e) instead.", "why": "Both runs wrote malformed four-item modal triples"},
{"op": "modify", "old": "- 开始 / 继续 + verb: the golds use two forms. In news reports (t0017) the started event is the head: 反对派 开始 联合 → (联合-01 :ARG0 (反对派) :ARG1-of (开始-01 :aspect performance)); 继续 进行 → (进行-01 :ARG1-of (继续-01)). In encyclopedia histories (t0003) 开始-01 / 继续-01 is the head with the verb as ARG1: 继续 限于 卑诗省 以内 广播 → (继续-01 :ARG1 (限于-02 :ARG0 X :ARG1 (以内 :op1 province) :ARG2 (广播-01)) :aspect state); 开始 全国 播放 → (开始-01 :ARG0 X :ARG1 (播放-01 :aspect habitual)). 政变 is always the event 政变-01, never a plain noun.", "new": "- 继续 + verb → (继续-01 :ARG0 x :ARG1 V) as the head, in news (t0002) and in encyclopedias (t0003): 继续 展现 → (继续-01 :ARG1 (展现-01 …)); 车站 继续 关闭 → (继续-01 :ARG1 (关闭-01 :ARG1 车站)); 要求 美方 不 继续 泄露 → (继续-01 :polarity - :ARG1 (泄露-01 …)), with the negation on 继续-01. Never :mod (继续). 开始 + verb → (开始-01 :ARG1 V) likewise; only t0017 wrote (V :ARG1-of (开始-01)). 政变 is always the event 政变-01, never a plain noun.", "why": "The t0002 gold made 继续-01 the head three times; the runs wrote :mod or dropped it"},
{"op": "modify", "old": "- 以方 / 以色列 方面 / 美方 → the named country node itself (country \"以色列\"), with no 方 node. A bare country word such as 以色列 is always (country :name …), never a plain (以色列) node. 哈马斯 → armed-organization.", "new": "- 以方 / 以色列 方面 → the named country node itself (country \"以色列\"), with no 方 node (t0018). 美方 as one token → (方 :mod (country :name (name :op1 \"美\"))) (t0002). A bare country word such as 以色列 is always (country :name …), never a plain (以色列) node. 哈马斯 → armed-organization.", "why": "The t0002 gold kept 方 for 美方"},
{"op": "modify", "old": "- Members picked out of a group: 遇难者 中 1 人 为 A ， 1 人 来自 B … → (include-91 :ARG1 (and :op1 (person :quant 1 …) :op2 …) :ARG2 (遇难者)); 31 人 死亡 ， 其中 27 人 为 儿童 → (人 :quant 31 :ARG2-of (include-91 :ARG1 (人 :quant 27 :ARG1-of (identity-91 :ARG2 (儿童))))). Never :part-of. 来自 X → (来自-01 :ARG0 person :ARG1 X). X 籍 / X 国籍 → (nationality :name …), not country.", "new": "- Members picked out of a group: 遇难者 中 1 人 为 A ， 1 人 来自 B … → (include-91 :ARG1 (and :op1 (person :quant 1 …) :op2 …) :ARG2 (遇难者)); 伤者 中 有 12 人 是 儿童 → (identity-91 :ARG1 (人 :quant 12 :ARG1-of (include-91 :ARG2 (者 :ARG0-of 伤-01))) :ARG2 (儿童)). Never :part-of and never exist-91 here. 来自 X → (来自-01 :ARG0 person :ARG1 X). X 籍 → t0018 wrote (nationality :name …); t0002 wrote (籍 :mod (country X)) as :mod of the identity-91. X 裔 → (裔 :mod place); 中东 → world-region.", "why": "The t0002 gold wrote include-91 for members, a 籍 node with a country, and 中东 as world-region"},
{"op": "modify", "old": "- With a date: (document-creation-time :before date-entity), then (date-entity :contained e) when the event lies inside that day, dayperiod or hours (8 日 被 淹没; 两小时 内 发出; 星期五 下午 受伤). With a year or month (2008 年 当选; 1969 年 10 月 招生), or when the event goes on past the date, write (date-entity :overlap e). The gold used :contained about 8 times in doc 8 and :overlap for years and months in doc 13.", "new": "- With a date: (document-creation-time :before date-entity), then (date-entity :overlap e). The t0002 and doc 13 golds used :overlap for every date, day dates and clock times included (2017 年 5 月 22 日 举行; 5 月 23 日 逮捕). Only doc 8 used :contained, for events inside hours (两小时 内 发出). Put the date-entity on the main event, not on a :temporal clause (爆炸-01 :temporal date, not 临近-01 :temporal date).", "why": "The t0002 gold used :overlap for day dates; the runs wrote :contained"},
{"op": "add", "new": "- In news reports, clauses that follow one another in time take consecutive, not and: 加入 黑帮 ， 近年 来 变成 激进 分子; 发现 可疑 物品 ， 出动 小组; 暂停 服务 ， 乘客 被 疏散 ， 车站 继续 关闭; 称 … ， 并 在 第二天 主持 … (t0002, 6 times). Use and only for parallel facts.", "why": "Both t0002 runs used and where the gold has consecutive"},
{"op": "add", "new": "- Forms from t0002: 确认 X 是 Y → (确认-02 :ARG1 X :ARG2 Y), with no 据 node and no identity-91. 有 消息 指 → 指-02. 自杀 攻击 → (攻击-01 :manner (自杀-01)). 认为 X 有 嫌疑 → (认为-02 :ARG1 X :ARG2 (exist-91 :ARG0 X :ARG1 (嫌疑 …))). 疑似 X 的 装置 → (装置 :ARG0-of (疑似-01 :ARG1 X)). 惹来 → 惹来-01. 现场 观众 / 附近 一家 酒店 → :place (现场) / (酒店 :place (附近) :quant 1 :unit (家)). Events marked 可能, events under 怀疑 and events under 疑似 → (author :neutral-affirmative e).", "why": "Recurring sense and structure misses in both t0002 runs"},
{"op": "add", "new": "- Named-entity forms from t0002. 欧霸杯 决赛 and 英格兰 超级 联赛 → game. 欧洲 足球 协会 → sports-organization. 白厅 → government-organization. 荷兰 阿贾克斯 → sports-organization \"荷兰\" \"阿贾克斯\". A named tour or concert keeps its quote marks and head nouns: “ 危险 女人 ” 巡回 演唱会 → (show \"“\" \"危险\" \"女人\" \"”\" \"巡回\" \"演唱会\"); 危险 尤物 世界 巡回 → (event, all four tokens). 曼彻斯特 维多利亚站 → (station \"维多利亚站\" :place (city \"曼彻斯特\")).", "why": "Both runs mistyped or split these names"}
]
```