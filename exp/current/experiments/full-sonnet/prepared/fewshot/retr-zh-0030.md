### Example 1 (chinese_umr-0007, sentence 8)

Sentence: 金田一 来到 夕闇岛 的 原因 则 是 因 鸟羽 美佐 的 邀请 而 来 。

(s8x / 来到-01
    :ARG0 (s8i2 / individual-person
        :name (s8n / name
            :op1 "金田一"))
    :ARG1 (s8i3 / island
        :name (s8n2 / name
            :op1 "夕闇岛"))
    :reason (s8x2 / 邀请-01
        :ARG0 (s8i4 / individual-person
            :name (s8n3 / name
                :op1 "鸟羽"
                :op2 "美佐"))
        :ARG1 s8i2
        :ARG2 (s8x3 / 来-01
            :ARG0 s8i2
            :ARG1 s8i3
            :aspect performance)
        :aspect performance)
    :aspect state)

Document-level relations among its own nodes: (document-creation-time :before s8x) (s8x :before s8x2) (s8x :overlap s8x3) (root :modal author) (author :full-affirmative s8x3) (author :full-affirmative s8x2) (author :full-affirmative s8x) (s8x :same-event s8x3)

### Example 2 (chinese_umr-0016, sentence 12)

Sentence: 港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大幅 提早 应对 。

(s12x / 形容-01
    :ARG0 (s12g / government-organization
        :name (s12n / name
            :op1 "港府"))
    :ARG1 (s12r / 雨势
        :possessor-of (s12l2 / city
            :name (s12n2 / name
                :op1 "香港")))
    :ARG2 (s12e / 遇-01
        :frequency (s12r3 / rate-entity-91
            :ARG1 1
            :ARG3 (s12t / temporal-quantity
                :quant 500
                :unit (s12x3 / 年)))
        :aspect habitual)
    :aspect state
    :ARG1-of (s12h2 / have-reason-91
        :ARG2 (s12h3 / have-value-91
            :ARG1 (s12x4 / 概率
                :mod (s12x6 / 达到-01
                    :ARG1 (s12x8 / 雨势
                        :mod (s12x9 / 如此))
                    :frequency (s12r5 / rate-entity-91
                        :ARG3 (s12t2 / temporal-quantity
                            :quant 1
                            :unit (s12x7 / 年)))))
            :ARG2 (s12r2 / rate-entity-91
                :ARG1 (s12x5 / 千分之二))
            :source (s12x10 / 雨量
                :ARG1-of (s12x11 / 记载-01
                    :aspect performance
                    :temporal (s12x12 / 过往)))
            :ARG2-of (s12h4 / have-reason-91
                :ARG1 (s12x2 / 应对-01
                    :aspect state
                    :ARG1-of (s12x13 / 提早-01
                        :ARG2 (s12x14 / 大幅))
                    :polarity -)))))

Document-level relations among its own nodes: (document-creation-time :before s12x) (present-reference :overlap s12e) (present-reference :overlap s12x6) (s12x :overlap s12x11) (s12x :before s12x13) (s12x13 :before s12x2) (root :modal author) (author :full-affirmative s12e) (author :full-affirmative s12x) (author :full-affirmative s12x11) (author :full-negative s12x2) (root :modal author)

### Example 3 (chinese_umr-0006, sentence 26)

Sentence: 而 优胜 设计 会 由 乔丹娜·布鲁斯特 穿着 并 刊载 在 2013 年 5 月 号 美丽佳人 美国版 的 封面 上

(s26a / and
    :op1 (s26x / 穿-01
        :ARG0 (s26i2 / individual-person
            :name (s26n / name
                :op1 "乔丹娜·布鲁斯特"))
        :ARG1 (s26x2 / 设计
            :mod (s26x3 / 优胜))
        :aspect performance)
    :op2 (s26x4 / 刊载-01
        :ARG0 (s26x5 / 封面
            :part (s26m / magazine
                :name (s26n2 / name
                    :op1 "美丽佳人"
                    :op2 "美国版")
                :time (s26d / date-entity
                    :year 2013
                    :month 5)))
        :ARG1 s26x
        :aspect performance))

Document-level relations among its own nodes: (document-creation-time :before s26x) (s26x :overlap s26x4) (root :modal author) (author :full-affirmative s26x) (author :full-affirmative s26x4)

### Example 4 (chinese_umr-0011, sentence 23)

Sentence: 根据 2013 年 厦门 晚报 的 报道 ， 福建省 厦门市 内 现在 还 有 总共 11 座 贞孝 节烈 牌坊 ， 而 湖南省 则 至少 有 1 座 。

(s23a / and-contrast
    :op1 (s23x / 有-03
        :ARG1 (s23p2 / place
            :name (s23n / name
                :op1 (s23p / province
                    :name (s23n4 / name
                        :op1 "福建省"))
                :op2 (s23c / city
                    :name (s23n5 / name
                        :op1 "厦门市"))))
        :ARG2 (s23x2 / 牌坊
            :mod (s23x3 / 贞孝)
            :mod (s23x4 / 节烈)
            :quant 11
            :unit (s23x5 / 座)
            :mod (s23x6 / 总共))
        :temporal (s23x7 / 现在)
        :mod (s23x8 / 还)
        :aspect state)
    :op2 (s23x9 / 有-03
        :ARG1 (s23p3 / province
            :name (s23n6 / name
                :op1 "湖南省"))
        :ARG2 (s23x10 / 牌坊
            :quant 1
            :unit (s23x11 / 座)
            :mod (s23x12 / 至少))
        :aspect state)
    :source (s23x13 / 报道
        :source (s23n2 / newspaper
            :name (s23n7 / name
                :op1 "厦门"
                :op2 "晚报")))
    :year 2013)

Document-level relations among its own nodes: (document-creation-time :overlap s23x) (document-creation-time :overlap s23x9) (root :modal author) (author :full-affirmative s23x) (author :full-affirmative s23x9)

### Example 5 (chinese_umr-0012, sentence 8)

Sentence: 阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 的 小宇宙 。”

(s8x / 表示-01
    :ARG0 (s8p / person
        :name (s8n / name
            :op1 "阿耀"))
    :ARG2 (s8n2 / newspaper
        :name (s8n3 / name
            :op1 "维基"
            :op2 "新闻"))
    :quote (s8i3 / identity-91
        :ARG1 (s8x18 / 压力)
        :ARG2 (s8x15 / 坏事
            :unit (s8x16 / 件)
            :quant (s8x17 / 一))
        :cause (s8h / have-condition-91
            :ARG1 (s8x2 / 推动-01
                :ARG0 (s8x3 / 压力)
                :ARG1 (s8x4 / 人
                    :quant (s8x5 / 一)
                    :unit (s8x6 / 个))
                :ARG2 (s8a / and
                    :op1 (s8x7 / 发挥-01
                        :ARG1 (s8x8 / 力
                            :mod (s8x9 / 所有)
                            :possessor-of (s8x10 / 他
                                :refer-person 3rd
                                :refer-number singular))
                        :aspect performance)
                    :op2 (s8x11 / 爆发-01
                        :ARG0 (s8x12 / 小宇宙
                            :possessor-of (s8s / s8x16))
                        :aspect performance))
                :aspect process)
            :ARG2 (s8x13 / 压力))
        :temporal (s8x14 / 有时)
        :aspect state
        :degree downtoner)
    :aspect performance)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s8x2) (author :full-affirmative s8p) (author :full-negative s8i3) (author :full-negative s8p) (s8p :full-affirmative s8x) (s8x4 :same-entity s8x10)

### Example 6 (chinese_umr-0014, sentence 4)

Sentence: 梵蒂冈 表示 ， 神父 可以 被 允许 在 某些 情况 下 ， 为 同性 伴侣 和 “ 非 传统 ” 伴侣 祝福 ， 但 这 不 应 成为 正式 教堂 仪式 的 一部分 ， 也 不 应 与 民事 结合 或 婚礼 联系 起来 。

(s4x / 表示-01
    :ARG0 (s4c2 / country
        :name (s4n / name
            :op1 (s4x2 / 梵蒂冈)))
    :ARG1 (s4a / and
        :op1 (s4x3 / 允许-01
            :ARG1 (s4x4 / 祝福-01
                :ARG0 (s4x5 / 神父)
                :ARG1 (s4a2 / and
                    :op1 (s4x6 / 伴侣
                        :mod (s4x7 / 同性))
                    :op2 (s4x8 / 伴侣
                        :mod (s4x9 / 非
                            :mod (s4x10 / 传统))))
                :condition (s4x11 / 情况
                    :mod (s4x12 / 某些))
                :aspect habitual)
            :aspect habitual)
        :op2 (s4b / but-91
            :ARG1 (s4x13 / 成为-01
                :ARG1 (s4x14 / 部分
                    :quant 1
                    :mod (s4x15 / 教堂
                        :mod (s4x16 / 正式)
                        :ARG1-of (s4x17 / 仪式-01)))
                :aspect habitual)
            :ARG2 (s4c / contact-01
                :ARG1 (s4a3 / or
                    :op1 (s4x18 / 结合-01
                        :ARG1 (s4x19 / 民事)
                        :aspect habitual)
                    :op2 (s4x20 / 婚礼))
                :aspect habitual))))

### Example 7 (chinese_umr-0011, sentence 4)

Sentence: 因为 每个 被 表扬 人士 的 生平 事迹 均 有 不同 ， 所以 贞孝节烈 牌坊 亦 会 被 区分 为 贞节 、 贞寿 、 贞烈 、 节孝 、 节烈 等 牌坊 。

(s4h / have-cause-91
    :ARG1 (s4q / 区分-01
        :ARG0 (s4a / 牌坊
            :mod (s4x9 / 贞孝节烈))
        :ARG1 (s4x7 / 牌坊
            :mod (s4a2 / and
                :op1 (s4x10 / 贞节)
                :op2 (s4x / 贞寿)
                :op3 (s4x11 / 贞烈)
                :op4 (s4x12 / 节孝)
                :op5 (s4x13 / 节烈)))
        :mod (s4i / 亦)
        :aspect performance)
    :ARG2 (s4x2 / 同-00
        :ARG0 (s4j / 事迹
            :possessor-of (s4p / 人士
                :ARG1-of (s4b / 表扬-01
                    :aspect performance)
                :quant (s4x4 / 每)
                :unit (s4x3 / 个))
            :mod (s4x6 / 生平))
        :polarity -
        :mod (s4x5 / 均)
        :aspect state))

Document-level relations among its own nodes: (document-creation-time :overlap s4q) (document-creation-time :overlap s4x2) (document-creation-time :before s4b) (root :modal author) (author :full-affirmative s4q) (author :full-affirmative s4x2)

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

### Example 9 (chinese_umr-0007, sentence 33)

Sentence: 鸟羽 美鹤 之后 表明 自己 其实 是 鸟羽 美悠 ， 即 鸟羽 美佐 的 姊姊 。

(s33x / 表明-01
    :ARG0 (s33i2 / individual-person
        :name (s33n / name
            :op1 "鸟羽"
            :op2 "美鹤"))
    :ARG1 (s33i3 / identity-91
        :ARG1 s33i2
        :ARG2 (s33i4 / individual-person
            :name (s33n2 / name
                :op1 "鸟羽"
                :op2 "美悠")
            :ARG1-of (s33h / have-rel-role-91
                :ARG2 (s33i5 / individual-person
                    :name (s33n3 / name
                        :op1 "鸟羽"
                        :op2 "美佐"))
                :ARG3 (s33x3 / 姊姊)))
        :aspect state)
    :temporal (s33x2 / 之后)
    :aspect state)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s33i3) (author :full-affirmative s33x)

### Example 10 (chinese_umr-0001, sentence 51)

Sentence: 新华网 、 《 东森 新闻 报 》 、 中央 电视台 网站 等 引用 报导 ， 形容 了 美国 白宫 安全 官员 开除 了 一 年轻 女 实习生 ， 因为 她 进入 白宫 引诱 布什总统 ， 而 幕后 的 操作者 可能 是 美国 民主党 。

(s51x / 引用-01
    :ARG0 (s51a / and
        :op1 (s51n / newspaper
            :name (s51n2 / name
                :op1 "新华网"))
        :op2 (s51n3 / newspaper
            :name (s51n4 / name
                :op1 "《"
                :op2 "东森"
                :op3 "新闻"
                :op4 "报"
                :op5 "》"))
        :op3 (s51n5 / newspaper
            :name (s51n6 / name
                :op1 "中央"
                :op2 "电视台"
                :op3 "网站"))
        :op4 (s51x2 / 等))
    :ARG1 (s51x3 / 报导-01
        :ARG0-of (s51x4 / 形容-01
            :ARG1 (s51h / have-reason-91
                :ARG1 (s51x5 / 开除-01
                    :ARG0 (s51x9 / 官员
                        :mod (s51x10 / 安全)
                        :place (s51b / building
                            :name (s51n7 / name
                                :op1 "白宫")
                            :place (s51c / country
                                :name (s51n8 / name
                                    :op1 "美国"))))
                    :ARG1 (s51x6 / 实习生
                        :mod (s51x7 / 女)
                        :mod (s51x8 / 年轻)
                        :quant 1)
                    :aspect performance
                    :quote s51x3)
                :ARG2 (s51a2 / and
                    :op1 (s51x11 / 进入-01
                        :ARG0 s51x6
                        :ARG1 s51b
                        :purpose (s51x12 / 引诱-01
                            :ARG0 s51x6
                            :ARG1 (s51i3 / individual-person
                                :name (s51n9 / name
                                    :op1 "布什总统"))
                            :aspect process
                            :quote s51x3)
                        :aspect performance
                        :quote s51x3)
                    :op2 (s51i2 / identity-91
                        :ARG1 (s51x13 / 者
                            :ARG0-of (s51x14 / 操作-01
                                :place (s51x15 / 幕后)
                                :aspect performance))
                        :ARG2 (s51p / political-party
                            :name (s51n10 / name
                                :op1 "美国"
                                :op2 "民主党"))
                        :aspect state
                        :quote s51x3)))
            :aspect performance)
        :aspect performance)
    :aspect performance)

Document-level relations among its own nodes: (document-creation-time :before s51x) (s51x :before s51x3) (s51x3 :overlap s51x4) (s51x4 :before s51x5) (s51x5 :before s51x11) (s51x11 :overlap s51x12) (s51x12 :before s51x14) (root :modal author) (s51a :partial-affirmative s51x5) (author :partial-affirmative s51x12) (author :partial-affirmative s51a) (author :partial-affirmative s51x11) (author :partial-affirmative s51a) (author :neutral-affirmative s51i2) (author :neutral-affirmative s51a) (author :full-affirmative s51x4) (author :full-affirmative s51a) (author :full-affirmative s51x3) (author :full-affirmative s51a) (author :full-affirmative s51x) (author :full-affirmative s51a)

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
