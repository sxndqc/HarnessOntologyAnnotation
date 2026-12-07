### Example 1 (chinese_umr-0002, sentence 13)

Sentence: 但 寺 的 礼拜者 否认 了 这 一 说法 ， 表示 “ 我们 不 知道 他 是 谁 。 我们 都 没见 过 他 。 ”

(s13b / but-91
    :ARG2 (s13a / and
        :op1 (s13x / 否认-01
            :ARG0 (s13x3 / 者
                :ARG0-of (s13x4 / 礼拜-00
                    :place (s13x5 / 寺)
                    :aspect habitual))
            :ARG1 (s13x6 / 说法
                :mod (s13x7 / 这)
                :quant 1)
            :aspect performance)
        :op2 (s13x2 / 表示-01
            :ARG0 s13x3
            :ARG1 (s13a2 / and
                :op1 (s13x8 / 知道-01
                    :ARG0 (s13p / person
                        :refer-person 1st
                        :refer-number plural)
                    :ARG1 (s13u / umr-unknown
                        :ARG1-of (s13i2 / identity-91
                            :ARG2 (s13p2 / person
                                :refer-number singular
                                :refer-person 3rd)
                            :aspect state))
                    :quote s13x2
                    :aspect state
                    :polarity -)
                :op2 (s13x9 / 见-01
                    :ARG0 s13p
                    :ARG1 s13p2
                    :mod (s13x11 / 都)
                    :quote s13x2
                    :aspect performance
                    :polarity -))
            :aspect performance)))

Document-level relations among its own nodes: (s13x :overlap s13x4) (s13x :overlap s13x2) (s13x2 :overlap s13x8) (s13x8 :overlap s13x9) (root :modal author) (s13x3 :full-affirmative s13x4) (author :full-affirmative s13x) (author :full-affirmative s13x3) (author :full-affirmative s13i2) (author :full-affirmative s13x3) (s13x3 :full-negative s13x8) (s13x3 :full-negative s13x9) (author :full-affirmative s13x2) (author :full-affirmative s13x3)

### Example 2 (chinese_umr-0016, sentence 7)

Sentence: 天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。

(s7x / 录得-01
    :ARG0 (s7o / organization
        :name (s7n / name
            :op1 "天文台"))
    :ARG1 (s7x4 / 雨量
        :quant 158.1
        :unit (s7x5 / 毫米)
        :frequency (s7x3 / 每小时)
        :ARG1-of (s7h / have-degree-91
            :ARG2 (s7x11 / 高)
            :ARG3 (s7x12 / 最)
            :range (s7x13 / 以来
                :op1 (s7x14 / 纪录
                    :ARG1-of (s7h2 / have-start-91
                        :ARG2 (s7d2 / date-entity
                            :year 1884))))))
    :aspect performance
    :duration (s7r / range-91
        :ARG1 (s7d3 / date-entity
            :time (s7x7 / 23h00m))
        :ARG2 (s7d4 / date-entity
            :dayperiod (s7x2 / 午夜))
        :temporal (s7d / date-entity
            :weekday (s7x6 / 星期四)
            :dayperiod (s7x16 / 晚))))

Document-level relations among its own nodes: (document-creation-time :before s7r) (s7r :contained s7x) (s7x :before s7h2) (root :modal author) (author :full-affirmative s7x) (root :modal author)

### Example 3 (chinese_umr-0018, sentence 18)

Sentence: 整个 逃离 追杀 的 距离 长达 2.43 公里 ， 过程 中 几乎 每 一 辆 车 都 被 精确 命中 ， 其中 第二 辆 车 更 被 直接 命中 。

(s18a / and
    :op1 (s18x / 长达-01
        :ARG0 (s18x2 / 距离
            :mod (s18x4 / 整个)
            :extent-of (s18x3 / 逃离-01
                :ARG1 (s18x15 / 追杀-01
                    :aspect activity)
                :aspect performance))
        :ARG1 (s18d / distance-quantity
            :quant 2.43
            :unit (s18x5 / 公里))
        :aspect state)
    :op2 (s18x6 / 命中-01
        :ARG1 (s18x7 / 车
            :mod (s18x8 / 每一辆
                :mod (s18x16 / 几乎)))
        :manner (s18x10 / 精确)
        :aspect performance
        :temporal (s18x13 / 中
            :op1 (s18x17 / 过程)))
    :op3 (s18x11 / 命中-01
        :ARG1 (s18x12 / 车
            :ord (s18o / ordinal-entity
                :value 2
                :unit (s18x9 / 辆)))
        :manner (s18x14 / 直接)
        :aspect performance
        :mode expressive))

Document-level relations among its own nodes: (document-creation-time :before s18x3) (s18x3 :overlap s18x15) (s18x15 :overlap s18x6) (s18x6 :overlap s18x11) (root :modal author) (author :full-affirmative s18x15) (author :full-affirmative s18x3) (author :full-affirmative s18x) (author :full-affirmative s18x6) (author :full-affirmative s18x11) (root :modal author)

### Example 4 (chinese_umr-0011, sentence 20)

Sentence: 如 民国 十三 年 十一 月 ， 四川 高等 检察厅 检察长 黄绶 为 成都 惨死 的 寡妇 牛萧福贞 撰写 碑文 。

(s20h / have-example-91
    :ARG1 (s20i2 / implicit-predicate)
    :ARG2 (s20x / 撰写-01
        :ARG0 (s20i4 / individual-person
            :name (s20n4 / name
                :op1 "黄绶")
            :ARG1-of (s20h2 / have-rel-role-91
                :ARG2 (s20o / organization
                    :name (s20n3 / name
                        :op1 "四川"
                        :op2 "高等"
                        :op3 "检察厅"))
                :ARG3 (s20x6 / 检察长)
                :aspect state))
        :ARG1 (s20x5 / 碑文)
        :affectee (s20i3 / individual-person
            :name (s20n2 / name
                :op1 "牛萧福贞"
                :ARG0-of (s20x3 / 惨死-01))
            :mod (s20x4 / 寡妇)
            :place (s20c / city
                :name (s20n5 / name
                    :op1 "成都")))
        :aspect performance)
    :aspect state
    :era (s20x7 / 民国
        :year (s20x8 / 十三)
        :month (s20x9 / 十一)))

Document-level relations among its own nodes: (document-creation-time :before s20x) (document-creation-time :before s20x3) (s20x :before s20x3) (past-reference :depends-on s20h) (root :modal author) (author :full-affirmative s20h2) (author :full-affirmative s20x) (author :full-affirmative s20h) (author :full-affirmative s20h)

### Example 5 (chinese_umr-0006, sentence 15)

Sentence: 每队 设计师 会 有 2500 美元 的 预算 和 两天 的 时间 完成 作品 ， 而 优胜者 会 获得 下一场 挑战 的 淘汰 豁免权

(s15a / and
    :op1 (s15h / have-91
        :ARG1 (s15x14 / 设计师
            :part (s15x15 / 每队))
        :ARG1 (s15a3 / and
            :op1 (s15x16 / 预算
                :ARG1-of (s15i2 / identity-91
                    :ARG2 (s15m / monetary-quantity
                        :unit (s15x17 / 美元)
                        :quant 2500)
                    :aspect state))
            :op2 (s15x18 / 时间
                :ARG1-of (s15i3 / identity-91
                    :ARG2 (s15t / temporal-quantity
                        :unit (s15x19 / 天)
                        :quant 2)
                    :aspect state)))
        :purpose (s15x20 / 完成-01
            :ARG0 s15x14
            :ARG1 (s15x21 / 作品)
            :aspect performance)
        :aspect state)
    :op2 (s15x7 / 获得-01
        :ARG0 (s15x8 / 优胜者)
        :ARG1 (s15x9 / 权
            :mod (s15x10 / 豁免-01
                :ARG1 (s15x11 / 淘汰-01
                    :ARG1 s15x8
                    :aspect process
                    :place (s15x12 / 挑战
                        :mod (s15x13 / 下一场)))
                :aspect process))
        :aspect performance))

Document-level relations among its own nodes: (document-creation-time :before s15h) (s15h :overlap s15x20) (s15h :after s15x7) (s15x7 :overlap s15x10) (s15x10 :overlap s15x11) (root :modal author) (author :full-affirmative s15x14) (author :full-affirmative s15x14) (author :full-affirmative s15x14) (author :full-affirmative s15x14) (s15x14 :full-affirmative s15x10) (s15x10 :unspecified s15x11) (s15x14 :full-affirmative s15x7) (s15x7 :unspecified s15x10) (author :full-affirmative s15x14)

### Example 6 (chinese_umr-0020, sentence 3)

Sentence: 本期 新闻 专题 ， 维基 新闻 记者 将 带 您 了解 中国 彩礼 的 实际 情况 。

(s3x / 带-03
    :ARG0 (s3x2 / 记者
        :ARG1-of (s3h / have-org-role-91
            :ARG2 (s3c / company
                :name (s3n3 / name
                    :op1 "维基"
                    :op2 (s3x11 / 新闻))
                :wiki "维基-新闻")))
    :ARG1 (s3x10 / 人
        :refer-person "2nd")
    :ARG2 (s3x5 / 了解-01
        :ARG0 s3x2
        :ARG1 (s3x6 / 情况
            :mod (s3x7 / 实际)
            :topic (s3x8 / 彩礼
                :place (s3x9 / 中国)))
        :aspect performance)
    :temporal (s3x12 / 专题
        :mod (s3x13 / 新闻)
        :unit (s3x15 / 期
            :quant (s3x16 / 本)))
    :aspect performance)

Document-level relations among its own nodes: (document-creation-time :depends-on s3x) (s3x :depends-on s3x5) (root :modal author) (author :full-affirmative s3x5) (author :full-affirmative s3x)

### Example 7 (chinese_umr-0002, sentence 55)

Sentence: 翌日 下午 搭乘 私人 飞机 抵 佛州 的 亚莉安娜 被 媒体 拍 到 神情 憔悴 ， 眼睛 浮肿 。

(s55a / and
    :op1 (s55x / 搭乘-01
        :ARG0 (s55i2 / individual-person
            :name (s55n / name
                :op1 "亚莉安娜")
            :ARG2-of (s55x3 / 拍到-01
                :ARG0 (s55x4 / 媒体)
                :aspect performance))
        :ARG1 (s55x5 / 飞机
            :mod (s55x6 / 私人))
        :temporal (s55d / date-entity
            :timezone (s55x7 / 下午)
            :day (s55x8 / 翌日))
        :aspect performance)
    :op2 (s55x2 / 抵-02
        :ARG0 s55i2
        :ARG1 (s55s / state
            :name (s55n2 / name
                :op1 "佛州"))
        :aspect performance)
    :op3 (s55h / have-mod-91
        :ARG1 (s55x9 / 神情
            :possessor s55i2)
        :ARG2 (s55x10 / 憔悴)
        :aspect state)
    :op4 (s55h2 / have-mod-91
        :ARG1 (s55x11 / 眼睛
            :part-of s55i2)
        :ARG2 (s55x12 / 浮肿)
        :aspect state))

Document-level relations among its own nodes: (document-creation-time :before s55x) (s55x :overlap s55x3) (s55x :after s55x2) (s55x2 :overlap s55h) (s55h :overlap s55h2) (document-creation-time :before s55d) (root :modal author) (author :full-affirmative s55x3) (author :full-affirmative s55x) (author :full-affirmative s55x2) (author :full-affirmative s55h) (author :full-affirmative s55h2)

### Example 8 (chinese_umr-0003, sentence 15)

Sentence: 罗渣士 当时 计划 将 之 从 有线 电视 台 转型 为 地面 广播 频道 ， 并 加入 11 种 语言 的 电视节目 。

(s15a / and
    :op1 (s15x / 计划-01
        :ARG0 (s15c / company
            :name (s15n / name
                :op1 "罗渣士"))
        :ARG1 (s15a2 / and
            :op1 (s15x7 / 转型-01
                :ARG0 (s15t / thing
                    :refer-person 3rd
                    :refer-number singular)
                :source (s15x11 / 电视台
                    :mod (s15x12 / 有线))
                :end-state (s15x8 / 频道
                    :mod (s15x9 / 广播
                        :mod (s15x10 / 地面)))
                :aspect process)
            :op2 (s15x2 / 加入-02
                :ARG0 s15c
                :ARG2 (s15x3 / 节目
                    :medium (s15x4 / 语言
                        :unit (s15x5 / 种)
                        :quant 11)
                    :mod (s15x6 / 电视))
                :aspect process))
        :aspect endeavor
        :temporal (s15x13 / 当时)))

Document-level relations among its own nodes: (s15x :overlap s15x7) (s15x :overlap s15x2) (root :modal author) (author :full-affirmative s15x7) (author :full-affirmative s15x2) (author :full-affirmative s15x)

### Example 9 (chinese_umr-0011, sentence 15)

Sentence: 建筑 形式 因应 各 地区 而 略有 不同 ， 但 一般 为 牌楼 形式 ， 少数 则 为 墓碑 形式 。

(s15c / contrast-01
    :ARG1 (s15x / 同-01
        :ARG0 (s15x2 / 形式
            :mod (s15x3 / 建筑))
        :reason (s15x4 / 因应-01
            :ARG1 (s15x5 / 地区
                :quant (s15x6 / 各))
            :aspect state)
        :aspect state
        :polarity -
        :mod (s15x15 / 略有))
    :ARG2 (s15a / and-contrast
        :ARG1 (s15i2 / identity-91
            :ARG1 (s15x16 / 一般
                :mod-of s15x2)
            :ARG2 (s15x8 / 形式
                :mod (s15x9 / 牌楼))
            :aspect state)
        :ARG2 (s15i3 / identity-91
            :ARG1 (s15x17 / 少数
                :mod-of s15x2)
            :ARG2 (s15x12 / 形式
                :mod (s15x13 / 墓碑))
            :aspect state))
    :aspect state)

Document-level relations among its own nodes: (document-creation-time :overlap s15x) (document-creation-time :overlap s15i2) (document-creation-time :overlap s15i3) (past-reference :depends-on s15x4) (root :modal author) (author :partial-affirmative s15x) (author :full-affirmative s15i2) (author :full-affirmative s15x4) (author :full-affirmative s15i3) (author :full-affirmative s15c) (author :full-affirmative s15i3) (s15x2 :subset-of s15x8)

### Example 10 (chinese_umr-0020, sentence 7)

Sentence: 但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。

(s7b / but
    :op1 (s7i2 / implicit-argument)
    :op2 (s7x / 导致-01
        :effect (s7x2 / 困难-01
            :ARG1 (s7x4 / 结婚
                :place (s7x5 / 国家
                    :name (s7n / name
                        :op1 "中国")))
            :degree (s7x3 / 极为))
        :cause (s7a / and
            :op1 (s7x9 / 出现-01
                :ARG1 (s7x13 / 现象
                    :mod (s7x14 / 萎缩-01
                        :ARG1 (s7x15 / 人口)
                        :aspect habitual))
                :place (s7x12 / 国家
                    :name (s7n2 / name
                        :op1 "中国"))
                :aspect habitual)
            :op2 (s7x6 / 均匀-01
                :ARG1 (s7x7 / 比例
                    :mod (s7x8 / 男女))
                :polarity -
                :aspect habitual))
        :temporal (s7x10 / 近年
            :mod (s7x11 / 来))
        :aspect performance))

Document-level relations among its own nodes: (document-creation-time :overlap s7b) (s7b :depends-on s7x9) (s7b :depends-on s7x14) (s7b :depends-on s7x6) (s7b :depends-on s7x) (root :modal author) (author :full-affirmative s7x14) (author :full-affirmative s7x9) (author :full-negative s7x6) (author :full-affirmative s7x)

### A passage with its document-level relations (chinese_umr-0001, sentences 1-5)

Input:

1	《 世界 新闻 周报 》 是 一份 已经 停止 发行 的 美国 超市 小报 ， 以 报导 奇闻 轶事 、 都 会 传奇 、 恶搞 新闻 而 闻名 。
2	该 周报 综合 了 各式各样 奇怪 的 新闻 与 专栏 ， 其中 许多 内容 都 未经 一般 的 新闻 查证 程序 。
3	该 周报 也 曾经 短暂 的 拥有 过 一个 属 自己 的 电视 节目 。
4	目前 《 世界 新闻 周报 》 的 纸本 已经 停刊 ， 不过 仍 继续 发行 网络版 。
5	由于 其 荒诞不经 的 内容 ， 该 周报 被 称为 美国 历史 上 最富 创意 的 报纸 。

Answer:

# ::snt 1
# sentence level graph:
(s1i2 / identity-91
    :ARG1 (s1n / newspaper
        :name (s1n2 / name
            :op1 "《"
            :op2 "世界"
            :op3 "新闻"
            :op4 "周报"
            :op5 "》"))
    :ARG2 (s1x / 小报
        :mod (s1x2 / 超市)
        :place (s1c / country
            :name (s1n3 / name
                :op1 "美国"))
        :ARG1-of (s1x3 / 发行-01
            :ARG1-of (s1x4 / 停止-01
                :mod (s1x6 / 已经)
                :aspect state)
            :aspect habitual)
        :quant 1
        :unit (s1x5 / 份)
        :ARG1-of (s1x7 / 闻名-01
            :reason (s1x8 / 报导-01
                :ARG0 s1x
                :ARG1 (s1a / and
                    :op1 (s1a2 / and
                        :op1 (s1x9 / 奇闻)
                        :op2 (s1x10 / 轶事))
                    :op2 (s1x11 / 传奇
                        :mod (s1x13 / 都会))
                    :op3 (s1x12 / 新闻
                        :mod (s1x14 / 恶搞)))
                :aspect habitual)
            :aspect state))
    :aspect state)

# ::snt 2
# sentence level graph:
(s2a / and
    :op1 (s2x / 综合-01
        :ARG0 (s2x2 / 周报
            :mod (s2x3 / 该))
        :ARG1 (s2a2 / and
            :op1 (s2x4 / 新闻
                :mod (s2x6 / 各式各样)
                :mod (s2x7 / 奇怪))
            :op2 (s2x5 / 专栏
                :mod s2x6
                :mod s2x7))
        :aspect habitual)
    :op2 (s2x8 / 经-01
        :ARG0 (s2x9 / 内容
            :quant (s2x10 / 许多)
            :mod (s2x11 / 其中))
        :ARG1 (s2x12 / 程序
            :ARG0-of (s2i2 / identity-91
                :ARG1 (s2x13 / 查证-01
                    :ARG1 (s2x14 / 新闻)
                    :aspect process))
            :mod (s2x15 / 一般))
        :mod (s2x16 / 都)
        :aspect process))

# ::snt 3
# sentence level graph:
(s3x / 拥有-01
    :ARG0 (s3x2 / 周报
        :mod (s3x3 / 该))
    :ARG1 (s3x4 / 节目
        :medium (s3x5 / 电视)
        :ARG0-of (s3x6 / 属-02
            :ARG1 s3x2
            :aspect state)
        :quant 1
        :unit (s3x7 / 个))
    :mod (s3x8 / 也)
    :temporal (s3x9 / 曾经)
    :duration (s3x10 / 短暂)
    :aspect state)

# ::snt 4
# sentence level graph:
(s4b / but-91
    :ARG1 (s4x / 停刊-01
        :ARG0 (s4x5 / 纸本
            :part-of (s4n / newspaper
                :name (s4n2 / name
                    :op1 "《"
                    :op2 "世界"
                    :op3 "新闻"
                    :op4 "周报"
                    :op5 "》")))
        :temporal (s4x3 / 目前)
        :mod (s4x4 / 已经)
        :aspect performance)
    :ARG2 (s4x2 / 继续-01
        :ARG1 (s4x6 / 发行-01
            :ARG1 (s4x7 / 网络版)
            :aspect habitual)
        :mod (s4x8 / 仍)
        :aspect activity))

# ::snt 5
# sentence level graph:
(s5x / 称为-01
    :ARG1 (s5x2 / 周报
        :mod (s5x3 / 该))
    :ARG2 (s5x4 / 报纸
        :ARG1-of (s5h / have-degree-91
            :ARG2 (s5x5 / 富-01
                :ARG1 (s5x6 / 创意)
                :aspect state)
            :ARG3 (s5x7 / 最))
        :temporal (s5x8 / 上
            :op1 (s5x9 / 历史
                :place (s5c / country
                    :name (s5n / name
                        :op1 "美国")))))
    :reason (s5x10 / 内容
        :possessor s5x2
        :mod (s5x11 / 荒诞不经))
    :aspect performance)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x3)
        (s1x3 :overlap s1x4)
        (s1x7 :contained s1x3)
        (s1x3 :overlap s1x8)
        (document-creation-time :before s2x)
        (s2x :overlap s2x8)
        (s2x8 :overlap s2x13)
        (document-creation-time :before s3x)
        (s3x :overlap s3x6)
        (document-creation-time :depends-on s4x)
        (s4x :overlap s4x2)
        (s4x2 :overlap s4x6)
        (document-creation-time :depends-on s5x)
        (s5x :overlap s5x5))
    :modal ((root :modal author)
        (author :full-affirmative s1x4)
        (author :full-affirmative s1x3)
        (author :full-affirmative s1x8)
        (author :full-affirmative s1x7)
        (author :full-affirmative s1i2)
        (author :full-affirmative s2x)
        (author :partial-affirmative s2x13)
        (author :full-negative s2x8)
        (author :full-affirmative s3x6)
        (author :full-affirmative s3x)
        (author :full-affirmative s4x)
        (author :full-affirmative s4x6)
        (author :full-affirmative s4x2)
        (author :full-affirmative s5x5)
        (author :full-affirmative s5x))
    :coref ((s1n :same-entity s2x2)
        (s2x2 :same-entity s3x2)
        (s3x2 :same-entity s4n)
        (s4n :same-entity s5x2)))
