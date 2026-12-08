### Example 1 (chinese_umr-0009, sentence 3)

Sentence: 头戴 显示器 搭载 5 个 传感器 、 12 个 镜头 ， 并 为 两个 眼睛 各 配置 一面 4K 荧幕 ， 而 在 头盔 的 正面 有 一 面 荧幕 可 展示 用家 的 眼部 。

(s3a / and
    :op1 (s3x / 搭载-01
        :ARG1 (s3x2 / 显示器
            :mod (s3x3 / 头戴))
        :ARG2 (s3a2 / and
            :op1 (s3x4 / 传感器
                :quant 5
                :unit (s3x5 / 个))
            :op2 (s3x6 / 镜头
                :quant 12
                :unit (s3x7 / 个)))
        :aspect state)
    :op2 (s3x8 / 配置-01
        :ARG1 (s3x9 / 荧幕
            :quant 1
            :unit (s3x10 / 面)
            :mod (s3x11 / 4K)
            :affectee (s3x13 / 眼睛
                :quant 2
                :unit (s3x14 / 个)))
        :aspect state
        :mod (s3x12 / 各))
    :op3 (s3h / have-91
        :ARG1 (s3x23 / 头盔
            :place (s3x24 / 正面))
        :ARG2 (s3x15 / 荧幕
            :quant 1
            :unit (s3x17 / 面)
            :place-of (s3x16 / 展示-01
                :ARG1 (s3x18 / 眼部
                    :possessor-of (s3x19 / 用家))))
        :aspect state))

Document-level relations among its own nodes: (s3x :overlap s3x8) (s3x :overlap s3h) (present-reference :overlap s3x16) (present-reference :contained s3x) (root :modal author) (author :full-affirmative s3x) (author :full-affirmative s3x8) (author :full-affirmative s3h) (author :full-affirmative s3x)

### Example 2 (chinese_umr-0002, sentence 47)

Sentence: 在此 之前 ， 曼联 也 对外 声明 若 顺利 夺冠 将 不 举办 庆祝 游行 仪式 ， 此外 ， 瑞典 当地 乐团 在 获知 爆炸 事件 后 ， 决议 取消 出席 开幕 演出 ， 并 透过 声明 表示 ： 「 对 我们 而言 ， 这 不是 演出 的 时机 。 」

(s47a / and
    :op1 (s47x / 声明-01
        :ARG0 (s47s / sports-organization
            :name (s47n / name
                :op1 "曼联"))
        :ARG1 (s47h / have-condition-91
            :ARG1 (s47x6 / 举办-01
                :ARG0 s47s
                :ARG1 (s47x7 / 仪式
                    :mod (s47x8 / 游行-01
                        :purpose (s47x9 / 庆祝-01
                            :aspect process)
                        :aspect process))
                :aspect performance
                :polarity -)
            :ARG2 (s47x4 / 顺利-01
                :ARG0 (s47x5 / 夺冠-01
                    :ARG0 s47s
                    :aspect performance)
                :ARG0 s47s
                :aspect state))
        :aspect performance
        :temporal (s47x19 / 之前
            :op1 (s47t / thing
                :refer-number singular
                :refer-person 3rd))
        :mod (s47x23 / 也))
    :op2 (s47x2 / 决议-01
        :ARG0 (s47x12 / 乐团
            :place (s47x13 / 当地
                :op1 (s47c / country
                    :name (s47n2 / name
                        :op1 "瑞典"))))
        :ARG1 (s47x14 / 取消-01
            :ARG0 s47x12
            :ARG1 (s47x300 / 出席-01
                :ARG0 s47x12
                :ARG1 (s47x302 / 演出-01
                    :ARG0 s47x12
                    :mod (s47x303 / 开幕-01
                        :aspect process)
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :temporal (s47x10 / 后
            :op1 (s47x11 / 获知-01
                :ARG0 s47x12
                :ARG1 (s47x21 / 事件
                    :ARG1-of (s47i3 / identity-91
                        :ARG2 (s47x22 / 爆炸-01
                            :aspect performance)
                        :aspect state))
                :aspect performance))
        :aspect performance)
    :op3 (s47x3 / 表示-01
        :ARG1 (s47x20 / 言-01
            :ARG0 (s47i2 / identity-91
                :ARG1 (s47x18 / 这)
                :ARG2 (s47x16 / 时机
                    :temporal-of (s47x17 / 演出-01
                        :aspect process))
                :polarity -
                :aspect state
                :quote s47x3)
            :ARG1 (s47p / person
                :refer-number plural
                :refer-person 1st)
            :aspect state)
        :medium (s47x15 / 声明-01
            :ARG0 s47x12
            :aspect performance)
        :quote s47x12
        :aspect performance))

Document-level relations among its own nodes: (s47x :after s47x6) (s47x6 :overlap s47x9) (s47x :after s47x4) (s47x4 :overlap s47x5) (document-creation-time :before s47x2) (s47x2 :overlap s47x14) (s47x2 :before s47x11) (s47x11 :before s47x22) (s47x2 :overlap s47x3) (s47x3 :overlap s47x18) (s47x3 :overlap s47x15) (root :modal author) (author :full-affirmative s47x9) (author :full-affirmative s47s) (author :full-affirmative s47x8) (author :full-affirmative s47s) (author :full-negative s47x6) (author :full-negative s47s) (author :neutral-affirmative s47x5) (author :neutral-affirmative s47s) (author :neutral-affirmative s47x4) (author :neutral-affirmative s47s) (author :full-affirmative s47x) (author :full-affirmative s47s) (author :full-affirmative s47x303) (author :full-affirmative s47s) (author :full-affirmative s47x302) (author :full-affirmative s47s) (author :full-negative s47x300) (author :full-negative s47s) (s47s :full-affirmative s47x14) (author :full-affirmative s47x11) (author :full-affirmative s47s) (author :full-affirmative s47x2) (author :full-affirmative s47s) (author :full-negative s47x18) (author :full-negative s47s) (s47s :full-negative s47i2) (s47s :full-affirmative s47x15) (author :full-affirmative s47x3) (author :full-affirmative s47s) (author :full-affirmative s47x22) (author :full-affirmative s47i3)

### Example 3 (chinese_umr-0017, sentence 16)

Sentence: 1027 行动 在 掸邦 北部 停火 后 继续 进行 ， 谬杭 等 地区 于 2024 年 2 月 落入 若开 军部队 之 手 。

(s16c / consecutive
    :op1 (s16x2 / 进行-01
        :ARG1 (s16w / war
            :name (s16n / name
                :op1 "1027"
                :op2 "行动"))
        :aspect activity
        :ARG1-of (s16x3 / 继续-01)
        :temporal (s16x8 / 后
            :op1 (s16x9 / 停火-01
                :aspect performance)
            :place (s16x5 / 掸邦
                :part (s16x6 / 北部))))
    :op2 (s16x7 / 落入-01
        :ARG0 (s16x13 / 地区
            :example (s16c3 / county
                :name (s16n2 / name
                    :op1 "谬杭")))
        :ARG1 (s16m / military
            :name (s16n3 / name
                :op1 "若开"
                :op2 "军部队"))
        :time (s16d / date-entity
            :year 2024
            :month 2)
        :aspect performance))

Document-level relations among its own nodes: (document-creation-time :before s16x2) (document-creation-time :before s16x7) (root :modal author) (author :full-affirmative s16x2) (author :full-affirmative s16x7) (author :full-affirmative s16x9)

### Example 4 (chinese_umr-0002, sentence 23)

Sentence: 法国 内政 部长 热拉德 · 科隆博 告诉 法国 电视台 ， 萨尔曼 从 叙利亚 回来 ， 跟 伊斯兰国 有 “ 已 证实 的 ” 联系 。

(s23x / 告诉-01
    :ARG0 (s23i2 / individual-person
        :name (s23n / name
            :op1 "热拉德"
            :op2 "·"
            :op3 "科隆博")
        :ARG1-of (s23h / have-org-role-91
            :ARG2 (s23g / government-organization
                :name (s23n2 / name
                    :op1 "法国"
                    :op2 "内政"
                    :op3 "部"))
            :ARG3 (s23x2 / 部长)))
    :ARG1 (s23a2 / and
        :op1 (s23x9 / 回来-01
            :ARG1 (s23c5 / country
                :name (s23n9 / name
                    :op1 "叙利亚"))
            :aspect performance
            :quote s23x)
        :op2 (s23x4 / 联系-02
            :ARG1 (s23c2 / country
                :name (s23n4 / name
                    :op1 "伊斯兰国"))
            :aspect state
            :ARG1-of (s23x5 / 证实-01
                :aspect performance
                :quote s23x)
            :ARG1 (s23i3 / individual-person
                :name (s23n5 / name
                    :op1 "萨尔曼"))
            :quote s23x))
    :ARG2 (s23x3 / 电视台
        :place (s23c / country
            :name (s23n3 / name
                :op1 "法国")))
    :aspect performance)

Document-level relations among its own nodes: (document-creation-time :before s23x) (s23x :after s23x9) (s23x9 :overlap s23x4) (s23x4 :overlap s23x5) (root :modal author) (author :full-affirmative s23x5) (author :full-affirmative s23x) (author :full-affirmative s23x9) (author :full-affirmative s23x4)

### Example 5 (chinese_umr-0007, sentence 79)

Sentence: 在 接着 的 一个 星期 中 ， 其 销量 下降 至 13 , 753 套 游戏 ， 排行 第 16 。

(s79a / and
    :op1 (s79x / 下降-02
        :ARG0 (s79x2 / 销量
            :mod (s79t / thing
                :refer-number singular
                :refer-person 3rd))
        :ARG1 (s79x3 / 游戏
            :quant 13753
            :unit (s79x4 / 套))
        :temporal (s79x6 / 星期
            :quant 1
            :unit (s79x7 / 个)
            :ARG1-of (s79x8 / 接着-01
                :aspect state))
        :aspect state)
    :op2 (s79x5 / 排行-01
        :ARG0 s79x2
        :ARG1 (s79o / ordinal-entity
            :value 16)
        :aspect state))

Document-level relations among its own nodes: (s79x :overlap s79x8) (s79x :overlap s79x5) (root :modal author) (author :full-affirmative s79x8) (author :full-affirmative s79x) (author :full-affirmative s79x5)

### Example 6 (chinese_umr-0018, sentence 10)

Sentence: 据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。

(s10x11 / 报告-01
    :ARG0 (s10x12 / 观察员
        :ARG3-of (s10h / have-org-role-92
            :ARG2 (s10i2 / international-organization
                :name (s10n / name
                    :op1 "联合国"))))
    :ARG1 (s10x / 死亡-01
        :ARG0 (s10o / or
            :op1 (s10x3 / 营养不良-01)
            :op2 (s10x2 / 脱水-01))
        :ARG1 (s10x6 / 人
            :quant 31
            :ARG2-of (s10i3 / include-91
                :ARG1 (s10x4 / 人
                    :quant 27
                    :ARG1-of (s10i4 / identity-91
                        :ARG2 (s10x5 / 儿童)
                        :aspect state))))
        :place (s10l / local-region
            :name (s10n2 / name
                :op1 "加沙"))
        :aspect performance)
    :aspect performance)

Document-level relations among its own nodes: (document-creation-time :before s10x11) (s10x11 :before s10x3) (s10x3 :overlap s10x2) (s10x2 :after s10x) (root :modal author) (author :full-affirmative s10i4) (author :full-affirmative s10x) (author :full-affirmative s10x11) (root :modal author)

### Example 7 (chinese_umr-0006, sentence 1)

Sentence: 天桥 骄子 第十一季 是 一个 有关 时装 设计 的 实境 竞赛 节目 ， 在 2013 年 1 月 24 日 由 美国 首播

(s1i2 / identity-91
    :ARG1 (s1s / show
        :name (s1n / name
            :op1 "天桥"
            :op2 "骄子")
        :ARG0-of (s1x / 首播-01
            :place (s1c / country
                :name (s1n2 / name
                    :op1 "美国"))
            :temporal (s1d / date-entity
                :year 2013
                :month 1
                :day 24)
            :aspect performance)
        :ord (s1o / ordinal-entity
            :value 11
            :unit (s1x9 / 季)))
    :ARG2 (s1x2 / 节目
        :mod (s1x3 / 竞赛-01
            :aspect performance)
        :mod (s1x4 / 实境)
        :quant 1
        :unit (s1x5 / 个)
        :ARG0-of (s1x6 / 有关-01
            :ARG2 (s1x7 / 设计-01
                :ARG1 (s1x8 / 时装)
                :aspect performance)
            :aspect state))
    :aspect state)

Document-level relations among its own nodes: (s1d :overlap s1x) (document-creation-time :overlap s1i2) (root :modal author) (author :full-affirmative s1x) (author :full-affirmative s1x3) (author :full-affirmative s1x7) (author :full-affirmative s1x6) (author :full-affirmative s1i2)

### Example 8 (chinese_umr-0002, sentence 13)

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

### Example 9 (chinese_umr-0016, sentence 15)

Sentence: 使用 一亿五千万 港元 搭建 的 紧急 短讯 系统 ， 在 暴雨 中 没有 被 使用 ， 政务司 副 司长 卓永兴 说 ， “ 我 认为 所有 清醒 的 公众 都 知道 下 暴雨 ， 所以 没有 必要 用 紧急 短讯 系统 发信 告知 市民 如此 明显 的 情况 。”

(s15a2 / and
    :op1 (s15x / 使用-01
        :ARG1 (s15x6 / 系统
            :mod (s15x8 / 短讯
                :mod (s15x7 / 紧急))
            :ARG1-of (s15x2 / 搭建-01
                :aspect performance
                :manner (s15x12 / 使用-01
                    :ARG1 (s15m / monetary-quantity
                        :unit (s15x3 / 港元)
                        :quant "一亿五千万"))))
        :temporal (s15x4 / 暴雨)
        :polarity -
        :aspect performance)
    :op2 (s15x5 / 说-01
        :ARG0 (s15i3 / individual-person
            :name (s15n2 / name
                :op1 "卓永兴")
            :ARG1-of (s15h / have-org-role-91
                :ARG2 (s15g / government-organization
                    :name (s15n / name
                        :op1 "政务司"))
                :ARG3 (s15x9 / 副司长)))
        :ARG1 (s15x10 / 认为-01
            :ARG0 (s15p / person
                :refer-person 1st
                :refer-number singular)
            :ARG1 (s15x28 / 必要-01
                :ARG0 (s15x29 / 告知-01
                    :ARG1 (s15x18 / 情况
                        :mod (s15x19 / 明显
                            :mod (s15x20 / 如此)))
                    :ARG2 (s15x21 / 市民)
                    :instrument s15x6
                    :aspect performance)
                :polarity -
                :aspect state
                :ARG1-of (s15h2 / have-reason-91
                    :ARG2 (s15x11 / 知道-01
                        :ARG0 (s15x25 / 公众
                            :mod (s15x26 / 所有)
                            :mod (s15x27 / 清醒))
                        :ARG1 (s15x23 / 下-05
                            :ARG0 (s15x24 / 暴雨)
                            :aspect performance)
                        :aspect state))))))

Document-level relations among its own nodes: (document-creation-time :before s15x12) (s15x12 :overlap s15x2) (s15x2 :after s15x4) (s15x4 :contained s15x) (s15x :after s15x5) (s15x5 :overlap s15x10) (s15x10 :overlap s15x11) (s15x10 :overlap s15x28) (s15x28 :overlap s15x29) (s15i3 :full-affirmative s15x11) (root :modal author) (author :full-affirmative s15x2) (author :full-negative s15x) (author :full-affirmative s15x29) (author :full-negative s15x28) (author :full-affirmative s15x23) (author :full-affirmative s15x11) (s15i3 :full-negative s15x28)

### Example 10 (chinese_umr-0011, sentence 1)

Sentence: 贞孝 节烈 牌坊 为 牌坊 的 一种 ， 是 中国 古代 的 文化 产物 。

(s1i / identity-91
    :ARG1 (s1i2 / identity-91
        :ARG1 (s1x / 牌坊
            :mod (s1x4 / 贞孝)
            :mod (s1x8 / 节烈))
        :ARG2 (s1x5 / 牌坊
            :quant (s1x6 / 一)
            :unit (s1x7 / 种)))
    :ARG2 (s1x2 / 产物
        :mod (s1x3 / 文化)
        :era (s1x9 / 古代
            :place (s1c / country
                :name (s1n / name
                    :op1 "中国")))))

Document-level relations among its own nodes: (document-creation-time :overlap s1i) (document-creation-time :overlap s1i2) (root :modal author) (author :full-affirmative s1x) (author :full-affirmative s1i) (s1x2 :subset-of s1i2)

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
