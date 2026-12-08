### Example 1 (chinese_umr-0004, sentence 31)

Sentence: 这集 并非 戴 立克 首次 将 人类 改造 成其 同类 ， 在 《 背水一战 》 中 ， 戴 立克 就 有 此 计划 。

(s31a / and
    :op1 (s31i2 / identity-91
        :ARG1 (s31x / 集
            :mod (s31x2 / 这))
        :ARG2 (s31x3 / 改造-01
            :ARG0 (s31e / ethnic-group
                :name (s31n / name
                    :op1 "戴"
                    :op2 "立克"))
            :ARG1 (s31x4 / 人类)
            :ARG2 (s31x5 / 同类
                :possessor s31e)
            :ord (s31o / ordinal-entity
                :value 1
                :unit (s31x6 / 次))
            :aspect performance)
        :aspect state
        :polarity -)
    :op2 (s31h2 / have-91
        :ARG0 s31e
        :ARG1 (s31x7 / 计划
            :mod (s31x8 / 此))
        :mod (s31x9 / 就)
        :aspect state
        :place (s31s / show
            :name (s31n2 / name
                :op1 "背水一战"))))

Document-level relations among its own nodes: (document-creation-time :before s31x3) (s31x3 :overlap s31h2) (root :modal author) (author :full-affirmative s31x3) (author :full-negative s31i2) (author :full-affirmative s31h2)

### Example 2 (chinese_umr-0011, sentence 9)

Sentence: 中华民国 建立 后 ， 北洋 政府 仍 实行 贞节 旌表 。

(s9x / 实行-01
    :ARG0 (s9x2 / government
        :mod (s9x3 / 北洋))
    :ARG1 (s9x4 / 旌表
        :mod (s9x5 / 贞节))
    :mod (s9x6 / 仍)
    :temporal (s9x7 / 建立-01
        :ARG0 (s9c / country
            :name (s9n / name
                :op1 "中华民国"))
        :aspect performance
        :mod (s9x8 / 后))
    :aspect activity)

Document-level relations among its own nodes: (document-creation-time :before s9x) (document-creation-time :before s9x4) (s9x7 :after s9x) (root :modal author) (author :full-affirmative s9x7) (author :full-affirmative s9x)

### Example 3 (chinese_umr-0010, sentence 7)

Sentence: 但 近年 来 ， 中国 由于 出现 人口 萎缩 现象 ， 且 男女 比例 不 均匀 ， 导致 在 中国 结婚 极为 困难 。

(s7c / 导致-01
    :cause (s7a / and
        :op1 (s7x / 出现-01
            :ARG1 (s7x2 / 现象
                :mod (s7x5 / 萎缩
                    :ARG0 (s7x16 / 人口)
                    :aspect performance))
            :temporal (s7x3 / 来
                :op1 (s7x4 / 近年))
            :place (s7c2 / country
                :name (s7n3 / name
                    :op1 "中国"))
            :aspect performance)
        :op2 (s7x6 / 均匀-01
            :ARG1 (s7x10 / 比例
                :mod (s7x11 / 男女))
            :aspect state))
    :effect (s7x12 / 困难-01
        :ARG1 (s7x14 / 结婚
            :place (s7c3 / country
                :name (s7n / name
                    :op1 "中国")))
        :ARG2-of (s7h / have-degree-91
            :ARG1 s7x14)
        :aspect habitual)
    :aspect performance)

Document-level relations among its own nodes: (s7x :overlap s7x6) (s7x :after s7x14) (s7x3 :contained s7x) (s7x4 :contained s7x12) (s7x3 :contained s7x5) (author :full-affirmative s7x) (author :full-affirmative s7x6) (root :modal author) (author :full-affirmative s7x5) (author :full-affirmative s7x) (author :full-negative s7x6) (author :full-affirmative s7x12) (author :full-affirmative s7c) (author :partial-negative s7x14)

### Example 4 (chinese_umr-0015, sentence 8)

Sentence: 广州 市 教育局 强调 ， 不要 强制 要求 学生 统一 穿 校服 返校 。

(s8x / 强调-01
    :ARG0 (s8x2 / 教育局
        :place (s8x3 / 市
            :name (s8n / name
                :op1 "广州")))
    :ARG1 (s8x4 / 要求-01
        :ARG1 (s8x6 / 穿-01
            :ARG0 (s8x7 / 学生)
            :ARG1 (s8x8 / 校服)
            :mod (s8x5 / 统一)
            :purpose (s8x9 / 返校-01
                :aspect process)
            :aspect state)
        :mod (s8x11 / 强制))
    :aspect performance
    :ARG0 (s8g / government-organization
        :name (s8n2 / name
            :op1 "广州市"
            :op2 "教育局")))

Document-level relations among its own nodes: (s8x :depends-on s8x4) (s8x4 :depends-on s8x6) (root :modal author) (author :full-affirmative s8x9) (author :full-affirmative s8x6) (author :full-negative s8x4) (author :full-affirmative s8x) (author :full-affirmative s8x)

### Example 5 (chinese_umr-0005, sentence 32)

Sentence: 他 在 《 中国 艺术 报 》 发表 文章 时 还 表示 当时 国歌 的 教育 意识 也 存在 问题 。

(s32x / 表示-01
    :ARG0 (s32i2 / individual-person
        :refer-person 3rd
        :refer-number singular)
    :ARG1 (s32x4 / 存在-01
        :ARG0 (s32x6 / 意识
            :mod (s32x7 / 教育
                :mod (s32x8 / 国歌)))
        :ARG1 (s32x10 / 问题)
        :mod (s32x5 / 也)
        :temporal (s32x9 / 当时)
        :aspect state)
    :temporal (s32x2 / 发表-01
        :ARG0 s32i2
        :ARG1 (s32x3 / 文章)
        :place (s32n / newspaper
            :name (s32n2 / name
                :op1 "中国"
                :op2 "艺术"
                :op3 "报"))
        :aspect performance)
    :aspect state)

Document-level relations among its own nodes: (document-creation-time :before s32x) (s32x :overlap s32x4) (s32x :overlap s32x2) (root :modal author) (author :full-affirmative s32x4) (author :full-affirmative s32x2) (author :full-affirmative s32x)

### Example 6 (chinese_umr-0002, sentence 42)

Sentence: 后来 他 宣布 将 于 第二天 晚上 在 阿尔伯特 广场 举行 守夜 仪式 。

(s42x / 宣布-01
    :ARG0 (s42p / person
        :refer-number singular
        :refer-person 3rd)
    :ARG1 (s42x2 / 举行-01
        :ARG1 (s42x3 / 仪式
            :mod (s42x4 / 守夜))
        :place (s42p2 / park
            :name (s42n / name
                :op1 "阿尔伯特"
                :op2 "广场"))
        :aspect performance
        :temporal (s42x7 / 第二天
            :temporal (s42x8 / 晚上))
        :quote s42x)
    :aspect performance
    :temporal (s42x6 / 后来))

Document-level relations among its own nodes: (s42x :after s42x2) (s42x7 :overlap s42x) (root :modal author) (author :full-affirmative s42x2) (author :full-affirmative s42x) (s42p :full-affirmative s42x2) (author :full-affirmative s42p)

### Example 7 (chinese_umr-0017, sentence 6)

Sentence: 政变 后 的 几个 月 里 ， 反对派 开始 在 民族 团结 政府 周围 联合 起来 ， 向 军政府 发起 进攻 。

(s6c / consecutive
    :op1 (s6x11 / 联合-01
        :ARG0 (s6x2 / 反对派)
        :place (s6g / government-organization
            :name (s6n / name
                :op1 "民族"
                :op2 "团结"
                :op3 "政府")
            :mod (s6x6 / 周围))
        :ARG1-of (s6x13 / 开始-01
            :aspect performance)
        :aspect activity)
    :op2 (s6x14 / 发起-01
        :ARG0 s6x2
        :ARG1 (s6x15 / 进攻-01
            :ARG1 (s6x16 / 军政府)
            :aspect performance)
        :aspect performance)
    :duration (s6t / temporal-quantity
        :temporal (s6x7 / 后
            :op1 (s6x8 / 政变-01))
        :mod (s6x9 / 里)
        :quant (s6x10 / 几)
        :unit (s6x12 / 个月)))

Document-level relations among its own nodes: (root :modal author)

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

### Example 9 (chinese_umr-0001, sentence 32)

Sentence: 此 新闻 历经 了 香港 《 文汇报 》 与 中国 新浪网 的 报导 与 大量 信件 转寄 ， 流传 甚广 ， 被 评为 「 2002 年 十大 假 新闻 」 之一 。

(s32a / and
    :op1 (s32x / 历经-01
        :ARG0 (s32x4 / 新闻
            :mod (s32x5 / 此))
        :ARG1 (s32a2 / and
            :op1 (s32x6 / 报导-01
                :ARG0 (s32n / newspaper
                    :name (s32n2 / name
                        :op1 "《"
                        :op2 "文汇报"
                        :op3 "》")
                    :place (s32c / city
                        :name (s32n3 / name
                            :op1 "香港")))
                :aspect performance)
            :op2 (s32x7 / 报导-01
                :ARG0 (s32n6 / newspaper
                    :name (s32n4 / name
                        :op1 "新浪网")
                    :place (s32c2 / country
                        :name (s32n5 / name
                            :op1 "中国")))
                :aspect performance)
            :op3 (s32x8 / 转寄-00
                :ARG1 (s32x9 / 信件
                    :quant (s32x10 / 大量))
                :aspect performance))
        :aspect performance)
    :op2 (s32x2 / 流传-01
        :ARG0 s32x4
        :degree intensifier
        :aspect state)
    :op3 (s32x3 / 评为-01
        :ARG1 s32x4
        :ARG2 (s32t / thing
            :ARG1-of (s32i2 / include-91
                :ARG2 (s32x11 / 新闻
                    :mod (s32x12 / 假)
                    :quant 10
                    :temporal (s32d / date-entity
                        :year 2002)
                    :ARG1-of (s32h / have-degree-91
                        :ARG2 (s32x13 / 大)))))
        :aspect performance))

Document-level relations among its own nodes: (document-creation-time :before s32x) (s32x :before s32x6) (s32x :before s32x7) (s32x :before s32x8) (s32x :overlap s32x2) (s32x :overlap s32x3) (root :modal author) (author :full-affirmative s32x6) (author :full-affirmative s32x7) (author :full-affirmative s32x8) (author :full-affirmative s32x) (author :full-affirmative s32x2) (author :full-affirmative s32x3) (s32x4 :same-entity s32t)

### Example 10 (chinese_umr-0004, sentence 24)

Sentence: 不久 后 ， 博士 醒来 ， 意识 到 人们 已 被 改造 成戴 立克 。

(s24c / consecutive
    :op1 (s24x / 醒来-01
        :ARG0 (s24x3 / 博士)
        :temporal (s24x4 / 后
            :ARG0 (s24x5 / 不久))
        :aspect state)
    :op2 (s24x2 / 意识-01
        :ARG0 s24x3
        :ARG1 (s24x6 / 改造-01
            :ARG1 (s24x7 / 人们)
            :ARG2 (s24e / ethnic-group
                :name (s24n / name
                    :op1 "戴"
                    :op2 "立克"))
            :mod (s24x8 / 已))))

Document-level relations among its own nodes: (s24x :after s24x2) (s24x2 :before s24x6) (root :modal author) (author :full-affirmative s24x)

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
