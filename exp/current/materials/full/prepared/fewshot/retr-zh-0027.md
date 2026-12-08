### Example 1 (chinese_umr-0002, sentence 20)

Sentence: 警方 还 在 曼彻斯特 南部 的 另外 两个 地点 展开 行动 ， 并 突袭 了 华里区 的 一个 住址 ， 逮捕 了 三名 可能 是 支援 袭击者 “ 网络 ” 的 人士 。

(s20a / and
    :op1 (s20x / 展开-01
        :ARG0 (s20x4 / 警方)
        :ARG1 (s20x5 / 行动-01
            :ARG0 s20x4
            :aspect activity)
        :place (s20x6 / 地点
            :mod (s20x7 / 另外)
            :quant 2
            :unit (s20x8 / 个)
            :place (s20x9 / 南部
                :part-of (s20c / city
                    :name (s20n / name
                        :op1 "曼彻斯特"))))
        :aspect performance
        :mod (s20x19 / 还))
    :op2 (s20x2 / 突袭-01
        :ARG0 s20x4
        :ARG1 (s20x10 / 住址
            :quant 1
            :unit (s20x11 / 个)
            :place (s20c2 / city-district
                :name (s20n2 / name
                    :op1 "华里区")))
        :aspect performance)
    :op3 (s20x3 / 逮捕-01
        :ARG0 s20x4
        :ARG1 (s20x12 / 人士
            :quant 3
            :unit (s20x13 / 名)
            :ARG0-of (s20x14 / 支援-01
                :ARG1 (s20x15 / 网络
                    :part-of (s20x16 / 者
                        :ARG0-of (s20x17 / 袭击-01
                            :aspect performance)))
                :aspect habitual))
        :aspect performance))

Document-level relations among its own nodes: (document-creation-time :before s20x) (s20x :overlap s20x5) (s20x5 :overlap s20x2) (s20x2 :overlap s20x3) (s20x3 :before s20x14) (s20x14 :overlap s20x17) (root :modal author) (author :full-affirmative s20x5) (author :full-affirmative s20x) (author :full-affirmative s20x2) (author :full-affirmative s20x17) (author :full-affirmative s20x14) (author :full-affirmative s20x3) (author :neutral-affirmative s20x14)

### Example 2 (chinese_umr-0002, sentence 10)

Sentence: 歌手 格兰德 并未 在 事件 中 受伤 。

(s10x / 受伤-01
    :ARG0 (s10i2 / individual-person
        :name (s10n / name
            :op1 "格兰德")
        :ARG1-of (s10i3 / identity-91
            :ARG2 (s10x2 / 歌手)))
    :place (s10x3 / 事件)
    :aspect performance
    :polarity -)

Document-level relations among its own nodes: (document-creation-time :before s10x) (root :modal author) (author :full-negative s10x)

### Example 3 (chinese_umr-0006, sentence 5)

Sentence: 而 冠军 设计师 可 得到 美丽佳人 的 杂志 内页 特别 专访 、 一辆 2013年 型 Lexus GS 汽车 、 由 惠普公司 提供 价值 五万美元 的 科技 和 设备 、 由 欧莱雅 提供 的 十万美元 创业金 ， 以及 获得 在 罗德与泰勒 销售 其 设计 的 成衣 的 机会

(s5a / and
    :op1 (s5x / 得到-01
        :ARG0 (s5x2 / 设计师
            :mod (s5x3 / 冠军))
        :ARG1 (s5a2 / and
            :op1 (s5x4 / 专访-01
                :ARG0 (s5m3 / magazine
                    :name (s5n / name
                        :op1 "美丽佳人"))
                :ARG1 s5x2
                :mod (s5x5 / 内页
                    :part (s5x6 / 杂志))
                :mod (s5x8 / 特别)
                :aspect performance)
            :op2 (s5v / vehicle
                :name (s5n2 / name
                    :op1 "Lexus"
                    :op2 "GS"
                    :op3 "汽车")
                :mod (s5x9 / 型
                    :temporal (s5d / date-entity
                        :year 2013))
                :quant 1
                :unit (s5x10 / 辆))
            :op3 (s5a3 / and
                :op1 (s5x11 / 科技)
                :op2 (s5x12 / 设备)
                :ARG1-of (s5x13 / 提供-01
                    :ARG0 (s5c / company
                        :name (s5n3 / name
                            :op1 "惠普公司"))
                    :aspect performance)
                :ARG0-of (s5x14 / 价值-01
                    :ARG1 (s5m / monetary-quantity
                        :unit (s5x15 / 美元)
                        :quant (s5x7 / 50000))
                    :aspect state))
            :op4 (s5x17 / 创业金
                :ARG1-of (s5x20 / 提供-01
                    :ARG0 (s5c2 / company
                        :name (s5n4 / name
                            :op1 "欧莱雅"))
                    :aspect performance)
                :ARG1-of (s5i2 / identity-91
                    :ARG2 (s5m2 / monetary-quantity
                        :unit (s5x16 / 美元)
                        :quant (s5x18 / 100000))
                    :aspect state)))
        :aspect performance)
    :op2 (s5x27 / 获得-01
        :ARG0 s5x2
        :ARG1 (s5x21 / 机会
            :ARG1-of (s5i3 / identity-91
                :ARG1 (s5x22 / 销售-01
                    :ARG1 (s5x23 / 成衣
                        :ARG1-of (s5x24 / 设计-01
                            :ARG0 s5x2
                            :aspect performance))
                    :place (s5c3 / company
                        :name (s5n5 / name
                            :op1 "罗德与泰勒"))
                    :aspect performance)
                :aspect state))
        :aspect performance))

Document-level relations among its own nodes: (document-creation-time :before s5x) (s5x :overlap s5x4) (s5x :overlap s5x13) (s5x :overlap s5x14) (s5x :overlap s5x20) (s5x :overlap s5x27) (s5x27 :overlap s5x22) (s5x22 :before s5x24) (root :modal author) (author :full-affirmative s5x4) (author :full-affirmative s5x13) (author :full-affirmative s5x14) (author :full-affirmative s5x20) (author :full-affirmative s5i2) (author :neutral-affirmative s5x) (author :full-affirmative s5x24) (author :full-affirmative s5x22) (author :full-affirmative s5i3) (author :neutral-affirmative s5x27)

### Example 4 (chinese_umr-0003, sentence 27)

Sentence: 除了 从 海外 购入 电视 节目 外 ， 城市 电视 亦 有 自制 电视 节目 以 满足 CRTC 所 定下 的 本地 制作 条款 。

(s27s / subtract-91
    :ARG1 (s27x / 自制-01
        :ARG0 (s27c / company
            :name (s27n2 / name
                :op1 "城市"
                :op2 "电视"))
        :ARG1 (s27x8 / 节目
            :mod (s27x9 / 电视))
        :purpose (s27x2 / 满足-01
            :ARG2 (s27x3 / 条款
                :ARG1-of (s27x4 / 定下-01
                    :ARG0 (s27g / government-organization
                        :name (s27n / name
                            :op1 "CRTC"))
                    :aspect performance)
                :mod (s27x5 / 制作-01
                    :place (s27x6 / 本地)
                    :aspect performance))
            :aspect performance)
        :mod (s27x7 / 亦)
        :aspect performance)
    :ARG2 (s27x10 / 购入-01
        :ARG1 (s27x12 / 节目
            :mod (s27x13 / 电视))
        :place (s27x11 / 海外)
        :aspect performance))

Document-level relations among its own nodes: (document-creation-time :before s27x) (s27x :overlap s27x2) (s27x :overlap s27x5) (s27x :overlap s27x10) (root :modal author) (author :full-affirmative s27x4) (author :full-affirmative s27x5) (author :full-affirmative s27x2) (author :full-affirmative s27x) (author :full-affirmative s27x10)

### Example 5 (chinese_umr-0008, sentence 7)

Sentence: 金币 投产 后 的 第一 年 就 出产 了 超过 10 万 枚 ， 但 其 流通 程度 非常 有限 。

(s7b / but-91
    :op1 (s7x / 出产-01
        :ARG1 (s7x1 / 金币
            :ARG1-of (s7x9 / 超过
                :unit (s7x10 / 枚)
                :quant "10万"
                :aspect performance))
        :aspect performance
        :temporal (s7x3 / 后
            :op1 (s7x4 / 投产-01
                :ARG1 s7x1
                :temporal (s7t2 / temporal-quantity
                    :unit (s7x6 / 年)
                    :ord (s7o / ordinal-entity
                        :value (s7x5 / 1)))
                :aspect performance)))
    :op2 (s7x7 / 有限-01
        :ARG0 (s7x11 / 流通-01
            :part (s7x2 / 程度))
        :degree (s7x8 / 非常)
        :aspect state))

Document-level relations among its own nodes: (document-creation-time :before s7x) (s7x :after s7x7) (root :modal author) (author :full-affirmative s7x9) (author :full-affirmative s7x) (author :full-affirmative s7x4) (author :full-affirmative s7x7) (author :full-affirmative s7x)

### Example 6 (chinese_umr-0007, sentence 13)

Sentence: 但 美鹤 随即 被 矿工 领袖 日冲龙平 带走 。

(s13b / but-91
    :ARG1 (s13x / 带走-01
        :ARG0 (s13i2 / individual-person
            :name (s13n / name
                :op1 "日冲龙平")
            :ARG1-of (s13i4 / identity-91
                :ARG2 (s13x3 / 领袖
                    :mod (s13x4 / 矿工))
                :aspect state))
        :ARG1 (s13i3 / individual-person
            :name (s13n2 / name
                :op1 "美鹤"))
        :temporal (s13x2 / 随即)
        :aspect performance))

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s13i4) (author :full-affirmative s13x)

### Example 7 (chinese_umr-0003, sentence 24)

Sentence: 新 时代 遂 于 2012 年 6 月 重新 申请 创办 「 Talentvision II 」 ， 并于 2013 年 2 月 再次 获批 ， 再 于 同年 5 月 23 日以 「 城市 2 高清 台 」 的 名义 启播 。

(s24a / and
    :op1 (s24x / 申请-01
        :ARG0 (s24c / company
            :name (s24n2 / name
                :op1 "新"
                :op2 "时代"))
        :ARG1 (s24x2 / 创办-01
            :ARG0 s24c
            :ARG1 (s24b / broadcast-program
                :name (s24n / name
                    :op1 "Talentvision"
                    :op2 "II"))
            :aspect process)
        :temporal (s24d / date-entity
            :year 2012
            :month 6)
        :mod (s24x3 / 重新)
        :aspect performance
        :mod (s24x12 / 遂))
    :op2 (s24x13 / 批-01
        :aspect performance
        :mod (s24x6 / 再次)
        :temporal (s24d2 / date-entity
            :month 2
            :year 2013))
    :op3 (s24x7 / 启-01
        :ARG1 (s24x8 / 播-01
            :aspect habitual)
        :temporal (s24d3 / date-entity
            :year 2013
            :month 5
            :day 23)
        :mod (s24x9 / 名义
            :name (s24n3 / name
                :op1 (s24x10 / 城市2)
                :op2 (s24x11 / 高清台)))
        :aspect performance))

Document-level relations among its own nodes: (s24d :overlap s24x) (s24x :overlap s24x2) (s24d2 :overlap s24x13) (s24d3 :overlap s24x7) (s24x7 :overlap s24x8) (document-creation-time :overlap s24d) (root :modal author) (author :full-affirmative s24c) (author :full-affirmative s24c) (author :full-affirmative s24c) (s24c :full-affirmative s24x7) (s24x7 :unspecified s24x8) (author :full-affirmative s24c)

### Example 8 (chinese_umr-0002, sentence 33)

Sentence: BBC 报道 称 ： “ 英国 政府 和 警察 在 美国 报纸 明显 展示 曼彻斯特 爆炸案 现场 的 照片 后 表示 愤怒 。 反恐 警察 主任 表示 泄露 无形中 摧毁 了 他们 的 调查 行动 及 受害者 目击者 的 自信 。 白厅 消息 人士 补充 道 ： ‘ 我们 深感 愤怒 ， 这种 行为 绝对 不能 接受 。 ’

(s33x / 称-02
    :ARG0 (s33x2 / 报道-01
        :ARG0 (s33c / company
            :name (s33n / name
                :op1 "BBC"))
        :aspect performance)
    :ARG1 (s33a / and
        :op1 (s33x3 / 表示-01
            :ARG0 (s33a2 / and
                :op1 (s33x4 / 政府
                    :place (s33c2 / country
                        :name (s33n2 / name
                            :op1 "英国")))
                :op2 (s33x5 / 警察
                    :place s33c2))
            :ARG1 (s33x6 / 愤怒-01
                :ARG0 s33a2
                :aspect state
                :quote s33x2)
            :temporal (s33x7 / 后
                :op1 (s33x8 / 展示-01
                    :ARG0 (s33x10 / 报纸
                        :place (s33c3 / country
                            :name (s33n3 / name
                                :op1 "美国")))
                    :ARG1 (s33x9 / 照片
                        :topic (s33x11 / 爆炸案
                            :place (s33c4 / city
                                :name (s33n4 / name
                                    :op1 "曼彻斯特")))
                        :mod (s33x12 / 现场))
                    :manner (s33x13 / 明显)
                    :aspect performance
                    :quote s33x2))
            :aspect performance
            :quote s33x2)
        :op2 (s33x14 / 表示-01
            :ARG0 (s33x16 / 主任
                :mod (s33x17 / 警察
                    :ARG0-of (s33x18 / 反-01
                        :ARG1 (s33x19 / 恐))))
            :ARG1 (s33x20 / 摧毁-01
                :ARG0 (s33x21 / 泄露-02
                    :aspect performance)
                :ARG1 (s33a3 / and
                    :op1 (s33x23 / 行动-01
                        :ARG1 (s33x24 / 调查-01
                            :ARG0 s33x17
                            :aspect activity)
                        :aspect activity)
                    :op2 (s33x25 / 自信-01
                        :ARG0 (s33x27 / 者
                            :ARG0-of (s33x28 / 受害-01
                                :aspect performance)))
                    :op3 (s33x26 / 自信-01
                        :ARG0 (s33x29 / 者
                            :ARG0-of (s33x30 / 目击-01
                                :aspect performance))))
                :mod (s33x22 / 无形中)
                :quote s33x2)
            :aspect performance
            :quote s33x2)
        :op3 (s33x15 / 道-01
            :ARG0 (s33x31 / 人士
                :mod (s33x32 / 消息)
                :place (s33g / government-organization
                    :name (s33n5 / name
                        :op1 "白厅")))
            :ARG1 (s33a4 / and
                :op1 (s33x34 / 愤怒-01
                    :ARG0 (s33p / person
                        :refer-person 1st
                        :refer-number plural)
                    :degree intensifier
                    :aspect state
                    :quote s33x15)
                :ARG0 (s33x36 / 接受-01
                    :ARG1 (s33x37 / 行为
                        :mod (s33x38 / 这种))
                    :mod (s33x39 / 绝对)
                    :aspect performance))
            :mod (s33x33 / 补充-01)
            :aspect performance
            :quote s33x2))
    :aspect performance)

Document-level relations among its own nodes: (document-creation-time :before s33x) (s33x :overlap s33x2) (s33x :overlap s33x3) (s33x3 :overlap s33x6) (s33x6 :before s33x8) (s33x :before s33x14) (s33x14 :before s33x20) (s33x20 :before s33x21) (s33x20 :overlap s33x23) (s33x23 :overlap s33x24) (s33x20 :before s33x28) (s33x20 :before s33x30) (root :modal author) (author :full-affirmative s33x2) (author :full-affirmative s33x2) (s33x2 :full-affirmative s33x6) (author :full-affirmative s33x8) (author :full-affirmative s33x2) (author :full-affirmative s33x3) (author :full-affirmative s33x2) (author :full-affirmative s33x21) (author :full-affirmative s33x2) (author :full-affirmative s33x24) (author :full-affirmative s33x2) (author :full-affirmative s33x23) (author :full-affirmative s33x2) (author :full-affirmative s33x28) (author :full-affirmative s33x2) (author :full-affirmative s33x30) (author :full-affirmative s33x2) (author :full-affirmative s33x14) (author :full-affirmative s33x2) (author :full-affirmative s33x34) (author :full-affirmative s33x2) (author :neutral-negative s33x36) (author :neutral-negative s33x2) (author :full-affirmative s33x15) (author :full-affirmative s33x2) (author :full-affirmative s33x) (author :full-affirmative s33x2)

### Example 9 (chinese_umr-0006, sentence 17)

Sentence: 而 同样 保持真我队 并 可 选择 梦之队 的 一名 队员 加入 保持真我队 ， 结果 他们 选择 了 Michelle

(s17c / consecutive
    :op1 (s17x4 / 选择-01
        :ARG0 (s17o / organization
            :name (s17n2 / name
                :op1 "保持真我队"))
        :ARG1 (s17x5 / 队员
            :unit (s17x6 / 名)
            :quant 1
            :part (s17o2 / organization
                :name (s17n3 / name
                    :op1 "梦之队"))
            :ARG0-of (s17x3 / 加入-01
                :ARG1 s17o))
        :aspect performance
        :mod (s17x7 / 同样))
    :ARG2 (s17x / 选择-01
        :ARG0 s17o
        :ARG1 (s17i2 / individaul-person
            :name (s17n / name
                :op1 "Michelle"))
        :aspect performance
        :mod (s17x2 / 结果)))

Document-level relations among its own nodes: (document-creation-time :before s17x4) (s17x4 :overlap s17x3) (s17x4 :overlap s17x) (root :modal author) (author :neutral-affirmative s17x4) (author :full-affirmative s17x)

### Example 10 (chinese_umr-0010, sentence 7)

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
