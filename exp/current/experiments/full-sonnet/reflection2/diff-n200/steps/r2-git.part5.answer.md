## Errors
- **Clock times written without a variable.** Both runs did this in doc 12 (s28, s31), and the notes' own 介乎 example shows `:time (h10m00)` with no variable. Run 1 also wrote evening 7:30 / 11:30 as h07m30 / h11m30. The gold writes h19m30 / h23m30.
- **Some senses written as -00 or with the wrong sense, though PropBank has them:**
  - 达不到-00 should be 达到-01 :polarity -.
  - These were written -00 but have -01: 落地, 查访, 上报, 惨死, 褒扬, 准许, 附, 播出.
  - 区分-02 should be the gold's 区分-01 (ARG0 the thing divided).
  - 转型-03 should be the gold's 转型-01.
  - 限于 + verb should be 限于-02.
  - 有见于 / 见 lost its 见-01.
- **获 + X 发放 牌照.** Both runs made 发放-01 the root. The gold has 获-01 :ARG0 台, with 发放-01 inside 牌照. This is the light-verb rule again, so it needs a concrete example.
- **Sentence-initial 但.** Run 1 wrote `but-91 :ARG1 s9a`, which reuses a variable from another sentence. The gold has but-91 with only :ARG2.
- **The 不同 rule contradicts itself in the notes.** The gold uses 不同-01 for "与 X 不同" (two things compared). It uses 同-01 :polarity - only for one thing that 有/略有 不同.
- **Historical periods put under :temporal or :mod.** Examples: 古代, 封建 时代, 清代, 清代 当局. The gold uses :era.
- **Tokens joined again (run 1):** 广播范围, 摄影用具, 节目长度, 新文化运动, 最早.
- **Names:** 「 」 were kept as name tokens (Talentvision II, 中文 电视, 城市 2 高清 台). A place written before an organization name was put into the name (台湾 TVBS) instead of under :place.
- **Classifiers and amounts:**
  - 每个 was left unsplit.
  - 925 万 加元 became an odd `(万 :quant 925)` node; the gold has 9250000.
  - 半小时 was left as a bare concept; the gold has temporal-quantity 0.5.
- **Dated events.** The runs used `(DATE :contained EVENT)`; doc 12's gold used `(DATE :overlap EVENT)` throughout.
- **Coreference in encyclopedic documents:**
  - The gold linked the topic entity in nearly every sentence: 26 links in 25 sentences (the 牌坊 article) and 57 in 31 (the station article).
  - In doc 11 the runs under-linked, because the notes push for few links.
  - The exception in the notes is worded too narrowly ("single-company").

## Edits
```json
[
{"op":"modify","old":"  - 介乎 / between 10:00 和 12:00 → `(介乎-01 :ARG0 X :ARG1 (range :op1 (date-entity :time (h10m00)) :op2 (date-entity :time (h12m00))))`.","new":"- 介乎 / between 10:00 和 12:00 → `(介乎-01 :ARG0 X :ARG1 (range :op1 (s31d / date-entity :time (s31h / h10m00)) :op2 (s31d2 / date-entity :time (s31h2 / h12m00))))`: every hNNmNN node has its own variable. Evening times go to 24-hour form: 每晚 7 : 30 → h19m30, 当晚 11 : 30 → h23m30.","why":"the old example had no variables and both runs copied it; run 1 also wrote evening times as h07m30"},
{"op":"add","new":"- More senses that PropBank has: 达不到 → 达到-01 :polarity -; 落地-01 (ARG0 thing landing), 查访-01, 上报-01 (ARG1 info, ARG2 reported to), 惨死-01 (ARG0), 褒扬-01 (ARG1 praised), 准许-01 (ARG0 allower), 附-01, 常用-01, 播出-01, 区分-01 (ARG0 the thing divided, ARG1 the kinds; the gold did not use -02), 转型-01 (ARG0 the thing transformed, :source / :end-state; not -03). 限于 + a verb → 限于-02 (:ARG0 thing, :ARG1 range, :ARG2 the verb): 限于 卑诗省 以内 广播 → (限于-02 :ARG0 company :ARG1 (以内 …) :ARG2 (广播-01)). 有见于 / 见 X → keep 见-01 :ARG0 agent :ARG1 X inside the have-reason-91 :ARG2.","why":"both runs wrote -00 or the wrong sense for these in docs 11 and 12"},
{"op":"add","new":"- 获 X 发放 Y: 该台 于 1982 年 获 CRTC 发放 牌照 → (获-01 :ARG0 台 :ARG1 (牌照 :ARG1-of (发放-01 :ARG0 CRTC))). Do not make 发放 the root.","why":"both runs made 发放-01 the root; the gold uses 获-01"},
{"op":"add","new":"- A 但 / 然而 that opens a sentence and contrasts with the previous sentence → but-91 with only :ARG2. Never put a variable from another sentence into a graph (run 1 wrote but-91 :ARG1 s9a).","why":"cross-sentence variable in run 1; the gold has but-91 with only ARG2"},
{"op":"modify","old":"- **Negation written inside a word becomes the positive predicate plus `:polarity -`:** 不同 → 同-01 :polarity -; 不可 饶恕 → 饶恕-01 :polarity -; 不设 → 设-01 :polarity -; 并未 关怀 → 关怀-01 :polarity -. Exception: 无意 has its own roleset, 无意-01.","new":"- **Negation written inside a word becomes the positive predicate plus `:polarity -`:** 不可 饶恕 → 饶恕-01 :polarity -; 不设 → 设-01 :polarity -; 并未 关怀 → 关怀-01 :polarity -. For 不同: one thing that 有 / 略有 不同 → 同-01 :polarity -, but 与 X 不同 (two things compared) → 不同-01 :ARG0 (and X Y). Exception: 无意 has its own roleset, 无意-01.","why":"the doc 12 gold used 不同-01 for 与 X 不同; the old line contradicted the 不同-01 note"},
{"op":"modify","old":"  - Historical periods → `:era (清代)`.","new":"- Historical periods and ages → `:era`, on the event or on the entity, never :temporal or :mod: 在 清代 → :era (清代); 清代 当局 → (当局 :era (清代)); 封建 时代 → :era (时代 :mod 封建); 中国 古代 的 产物 → (产物 :era (古代 :place country)); 封建 社会 → (社会 :era (封建)).","why":"doc 11 gold used :era throughout; both runs wrote :temporal or :mod"},
{"op":"modify","old":"  - 有线 电视 → (电视 :mod 有线); 卫星 技术 → (技术 :mod 卫星); 少数 族裔 → (族裔 :mod 少数); 地面 广播 频道 → (频道 :mod (广播 :mod 地面)); 收费 电视 牌照 → (牌照 :mod (电视 :mod 收费)).","new":"- 有线 电视 → (电视 :mod 有线); 卫星 技术 → (技术 :mod 卫星); 少数 族裔 → (族裔 :mod 少数); 地面 广播 频道 → (频道 :mod (广播 :mod 地面)); 收费 电视 牌照 → (牌照 :mod (电视 :mod 收费)). Run 1 still joined 广播 范围, 摄影 用具, 节目 长度, 新文化 运动 and 最 早: each is two nodes (范围 :mod 广播), (运动 :mod 新文化), (长度 … 节目), (早 :degree 最).","why":"run 1 joined space-separated tokens again"},
{"op":"modify","old":"  - 一间 电视台 → :quant 1 :unit (间); 两条 频道 → :quant 2 :unit (条); 两项 交易 → :unit (项); 三套 电视剧 → :unit (套); 11 种 语言 → :unit (种); 一个 频道 → :unit (个); 两间 电视台; 7 名 工作者; 这座 牌坊 → :quant (这) :unit (座).","new":"- 一间 电视台 → :quant 1 :unit (间); 两条 频道 → :quant 2 :unit (条); 两项 交易 → :unit (项); 三套 电视剧 → :unit (套); 11 种 语言 → :unit (种); 一个 频道 → :unit (个); 两间 电视台; 7 名 工作者; 这座 牌坊 → :quant (这) :unit (座); 每个 人士 → (人士 :quant (每) :unit (个)); 一种 → :quant 一 :unit (种), never a 一种 node.","why":"the runs left 每个 and 一种 unsplit"},
{"op":"add","new":"- Money and fractions inside a quantity concept are multiplied out: 925 万 加元 → (monetary-quantity :quant 9250000 :unit (加元)); 380 万元 → :quant 3800000; 半小时 → (temporal-quantity :quant 0.5 :unit (小时)). Never a (万 :quant 925) node.","why":"the doc 12 gold multiplied these out; the runs wrote odd 万 nodes and a bare 半小时"},
{"op":"add","new":"- Name marks 「 」 are not name tokens: 「 Talentvision II 」 → :op1 \"Talentvision\" :op2 \"II\". A place written before an organization name goes under :place: 中国 中央 电视台 → (company :name (name :op1 \"中央\" :op2 \"电视台\") :place (country \"中国\")); 台湾 TVBS → (company \"TVBS\" :place (country-region \"台湾\")).","why":"run 1 kept 「 」 as name tokens; run 2 glued 台湾 into the TVBS name"},
{"op":"modify","old":"  - A dated event: `(document-creation-time :before DATE)` plus `(DATE :contained EVENT)` or `(DATE :overlap EVENT)`.","new":"- A dated event: `(document-creation-time :before DATE)` plus `(DATE :overlap EVENT)`, which the gold used for dates in doc 12, not :contained. Chain the other events of the sentence to the main one with :overlap / :before / :after.","why":"the doc 12 gold linked every date with :overlap; the runs used :contained"},
{"op":"modify","old":"- Only a long single-company document justified many links (about 50). The gold linked 该台 / 该国 / 该邦 to its named antecedent, and wrote `:subset-of` from each of two deals to 两项 交易.","new":"- Exception, encyclopedic articles about one topic (a station, a kind of monument): the gold linked the topic entity in almost every sentence (26 links in 25 sentences; 57 in 31). Link each later mention of the topic, including 该台 / 这座 X, to the first mention. Also link the second main organizations (CRTC, the parent company) when they recur, and write `:subset-of` from each of two deals to 两项 交易. Still no links between generic nouns or inside one sentence.","why":"docs 11 and 12 golds have dense links to the topic entity; doc 11 runs under-linked"}
]
```