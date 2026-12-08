### Example 1 (chinese_umr-0011, sentence 23)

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

### Example 2 (chinese_umr-0016, sentence 15)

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

### Example 3 (chinese_umr-0009, sentence 9)

Sentence: 微软 、 Google 等 科技 巨擎 陆续 投入 人工 智能 对话 平台 的 竞逐 ， 苹果 在 开发商 大会 上 就 没有 相关 的 新 产品 发布 。

(s9c / contrast-91
    :ARG1 (s9x / 投入-01
        :ARG0 (s9x19 / 巨擎
            :example (s9a2 / and
                :op1 (s9c4 / company
                    :name (s9n / name
                        :op1 "微软"))
                :op2 (s9c2 / company
                    :name (s9n2 / name
                        :op1 "Google")))
            :mod (s9x7 / 科技))
        :ARG1 (s9x2 / 竞逐-01
            :ARG1 (s9x3 / 平台
                :mod (s9x4 / 对话)
                :mod (s9x5 / 智能
                    :mod (s9x6 / 人工))))
        :mod (s9x9 / 陆续)
        :aspect performance)
    :ARG2 (s9x10 / 发布-01
        :ARG0 (s9c3 / company
            :name (s9n3 / name
                :op1 "苹果"))
        :ARG1 (s9x11 / 产品
            :mod (s9x12 / 新)
            :mod (s9x13 / 相关))
        :place (s9x14 / 大会
            :mod (s9x15 / 开发商))
        :temporal (s9x17 / 就)
        :polarity -
        :aspect performance))

Document-level relations among its own nodes: (s9x :overlap s9x10) (document-creation-time :before s9x) (author :full-negative s9x10) (root :modal author) (author :full-affirmative s9x) (author :full-negative s9x10) (author :full-affirmative s9x)

### Example 4 (chinese_umr-0014, sentence 3)

Sentence: 教宗 方济各 宣布 ， 神父 将 被 允许 在 某些 情况 下 为 同性 伴侣 祝福 ， 这 对 罗马 天主教会 中 的 同性恋 社区 具有 重要 意义 。

(s3x / 宣布-01
    :ARG0 (s3p / person
        :name (s3n / name
            :op1 "方济各")
        :ARG1-of (s3h / have-org-role-91
            :ARG3 (s3x2 / 教宗)))
    :ARG1 (s3x3 / 允许-01
        :ARG1 (s3x4 / 祝福-01
            :ARG0 (s3x5 / 神父)
            :ARG1 (s3x6 / 伴侣
                :mod (s3x7 / 同性))
            :condition (s3x8 / 情况
                :mod (s3x9 / 某些))
            :aspect performance)
        :ARG0-of (s3x10 / 具有-01
            :ARG1 (s3x15 / 意义
                :mod (s3x16 / 重要))
            :aspect state
            :affectee (s3x11 / 社区
                :part (s3x12 / 天主教会
                    :place (s3x13 / 罗马))
                :mod (s3x14 / 同性恋)))
        :aspect state)
    :aspect performance)

### Example 5 (chinese_umr-0002, sentence 23)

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

### Example 6 (chinese_umr-0005, sentence 1)

Sentence: 于海 ， 山东 日照 人 ， 中华 人民 共和国 军旅 指挥家 ， 国家 一级 指挥 ， 陆军 少将 军衔 ， 毕业 于 中央 音乐 学院 、 北京 大学 ， 1970 年 考入 中国 人民 解放军 军乐团 。

(s1a / and
    :op1 (s1i5 / identity-91
        :ARG1 (s1i3 / individual-person
            :name (s1n4 / name
                :op1 "于海"))
        :ARG2 (s1x11 / 人
            :place (s1c2 / city
                :name (s1n3 / name
                    :op1 "日照")
                :place (s1p / province
                    :name (s1n2 / name
                        :op1 "山东"))))
        :aspect state)
    :op2 (s1i6 / identity-91
        :ARG1 s1i3
        :ARG2 (s1x10 / 指挥家
            :ARG3-of (s1h3 / have-org-role-91
                :ARG2 (s1x12 / 军旅
                    :place (s1c / country
                        :name (s1n / name
                            :op1 "中华"
                            :op2 "人民"
                            :op3 "共和国")))))
        :aspect state)
    :op3 (s1i7 / identity-91
        :ARG1 s1i3
        :ARG2 (s1x6 / 指挥
            :mod (s1x7 / 国家)
            :mod (s1x8 / 一级))
        :aspect state)
    :op4 (s1i8 / implicit-predicate
        :ARG1 s1i3
        :ARG1 (s1x2 / 军衔
            :ARG1-of (s1i4 / identity-91
                :ARG2 (s1x3 / 少将
                    :mod (s1x4 / 陆军))))
        :aspect state)
    :op5 (s1x / 毕业-01
        :ARG0 s1i3
        :ARG1 (s1a2 / and
            :op1 (s1u / university
                :name (s1n5 / name
                    :op1 "中央"
                    :op2 "音乐"
                    :op3 "学院"))
            :op2 (s1u2 / university
                :name (s1n6 / name
                    :op1 "北京"
                    :op2 "大学")))
        :aspect performance)
    :op6 (s1x5 / 考入-01
        :ARG0 s1i3
        :ARG1 (s1o / organization
            :name (s1n7 / name
                :op1 "中国"
                :op2 "人民"
                :op3 "解放军"
                :op4 "军乐团"))
        :temporal (s1d2 / date-entity
            :year 1970)
        :aspect performance))

Document-level relations among its own nodes: (s1i6 :overlap s1i7) (s1i7 :overlap s1i8) (s1i8 :before s1x) (s1d2 :overlap s1x5) (root :modal author) (author :full-affirmative s1x) (author :full-affirmative s1x5) (author :full-affirmative s1i6) (author :full-affirmative s1i7) (author :full-affirmative s1i8)

### Example 7 (chinese_umr-0014, sentence 13)

Sentence: 例如 ， 教会 教导 同性恋 者 与 同性 吸引 “ 不 是 罪 ” ， 但 同性 性行为 却 是 。

(s13h / have-example-91
    :ARG2 (s13x / 教导-01
        :ARG0 (s13x7 / 教会)
        :ARG2 (s13c / contrast-91
            :ARG1 (s13i2 / identity-91
                :ARG1 (s13a / and
                    :op1 (s13x5 / 者
                        :mod (s13x6 / 同性恋))
                    :op2 (s13x3 / 吸引
                        :mod (s13x4 / 同性)))
                :ARG2 (s13x2 / 罪)
                :polarity -
                :aspect state)
            :ARG2 (s13i3 / identity-91
                :ARG1 (s13x8 / 性行为
                    :mod (s13x9 / 同性))
                :ARG2 (s13x10 / 罪)
                :aspect state))
        :aspect state))

### Example 8 (chinese_umr-0010, sentence 7)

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

### Example 9 (chinese_umr-0008, sentence 8)

Sentence: 虽然 美国 西岸 部分 地区 不 接受 纸币 ， 只能 使用 金币 和 银币 ， 但 东部 的 情况 截然 不同 ， 特别 是 在 经济 因 内战 爆发 而 陷入 动荡 后 ， 3 美元 金币 基本上 在 东部 的 商品 交易 中 难得 一见 ， 并且 此后 再也 没有 出现 过 大范围 流通 。

(s8b2 / but-91
    :op1 (s8a / and
        :op1 (s8x4 / 接受-01
            :ARG0 (s8x3 / 地区
                :mod (s8x8 / 部分)
                :place (s8x5 / 西岸
                    :part-of (s8c / country
                        :name (s8n / name
                            :op1 "美国"))))
            :ARG1 (s8x10 / 纸币)
            :aspect state)
        :op2 (s8x2 / 使用-01
            :ARG1 (s8a2 / and
                :op1 (s8x11 / 金币)
                :op2 (s8x12 / 银币))
            :mod (s8x6 / 只能)
            :aspect state))
    :op2 (s8j / 不同
        :ARG0 (s8k / 情况
            :place (s8c2 / country-region
                :name (s8n4 / name
                    :op1 "东部")))
        :aspect state
        :example (s8a3 / and
            :op1 (s8x17 / 一见
                :ARG1 (s8x18 / 金币
                    :quant 3
                    :unit (s8x19 / 美元))
                :place (s8c3 / country-region
                    :name (s8n3 / name
                        :op1 "东部")
                    :part-of (s8s / s8c))
                :aspect habitual
                :mod (s8x23 / 难得))
            :op2 (s8x24 / 出现-01
                :ARG1 (s8x15 / 流通
                    :ARG0 s8x18
                    :mod (s8x16 / 大范围))
                :aspect performance
                :mod (s8x14 / 再也))
            :temporal (s8x9 / 后
                :op1 (s8x13 / 陷入-01
                    :ARG0 (s8x21 / 经济)
                    :ARG1 (s8x7 / 动荡)
                    :reason (s8x20 / 爆发-01
                        :ARG0 (s8x22 / 内战))
                    :aspect performance)
                :mod (s8x / 特别)))))

Document-level relations among its own nodes: (s8x4 :contained s8x2) (s8x20 :after s8x13) (s8x13 :overlap s8x23) (s8x13 :after s8x24) (document-creation-time :before s8x4) (s8x20 :after s8x15) (s8x13 :after s8x17) (author :full-affirmative s8x2) (root :modal author) (author :full-negative s8x4) (author :full-affirmative s8x2) (author :full-affirmative s8j) (author :partial-negative s8x17) (author :full-negative s8x24) (author :full-affirmative s8x13)

### Example 10 (chinese_umr-0001, sentence 49)

Sentence: 《 大纪元 时报 》 、 《 自由 时报 》 引用 报导 ， 据 美国 世界 新闻 周报 报导 ， 传 恐怖 首脑 宾拉登 下令 八千名 身染 艾滋 的 美女 ， 专门 在 夜总会 和 酒吧 勾引 美国 大兵 ， 以 传播 世纪 绝症 给 他们 ， 以 削弱 美军 战力 。

(s49x / 引用-01
    :ARG0 (s49a / and
        :op1 (s49n / newspaper
            :name (s49n2 / name
                :op1 "《"
                :op2 "大纪元"
                :op3 "时报"
                :op4 "》"))
        :op2 (s49n3 / newspaper
            :name (s49n4 / name
                :op1 "《"
                :op2 "自由"
                :op3 "时报"
                :op4 "》")))
    :ARG1 (s49x2 / 报导-01
        :ARG1 (s49a2 / and
            :op1 (s49x20 / 据-02
                :ARG1 (s49x21 / 报导-01
                    :ARG0 (s49n9 / newspaper
                        :name (s49n10 / name
                            :op1 "美国"
                            :op2 "世界"
                            :op3 "新闻"
                            :op4 "周报")))
                :aspect state)
            :op2 (s49x3 / 传-01
                :ARG1 (s49x4 / 下令-01
                    :ARG0 (s49i3 / individual-person
                        :name (s49n8 / name
                            :op1 "宾拉登")
                        :ARG1-of (s49i4 / identity-91
                            :ARG2 (s49x18 / 首脑
                                :mod (s49x19 / 恐怖-01))))
                    :ARG1 (s49x5 / 美女
                        :ARG0-of (s49x6 / 勾引-01
                            :ARG1 (s49x15 / 大兵
                                :place (s49c / country
                                    :name (s49n6 / name
                                        :op1 "美国")))
                            :quote s49x2
                            :aspect process
                            :purpose (s49x7 / 传播-01
                                :ARG1 (s49x10 / 绝症
                                    :mod (s49x11 / 世纪))
                                :ARG2 (s49s / s49x13)
                                :quote s49x2
                                :aspect process
                                :purpose (s49x8 / 削弱-01
                                    :ARG1 (s49x9 / 战力
                                        :possessor (s49a3 / armed-organization
                                            :name (s49n5 / name
                                                :op1 "美军")))
                                    :quote s49x2
                                    :aspect process))
                            :mod (s49x12 / 专门)
                            :place (s49x13 / 酒吧)
                            :place (s49x14 / 夜总会))
                        :unit (s49x16 / 名)
                        :quant 8000
                        :ARG0-of (s49x17 / 染-02
                            :ARG1 (s49d / disease
                                :name (s49n7 / name
                                    :op1 "艾滋"))
                            :quote s49x2
                            :aspect process))
                    :quote s49x2
                    :aspect performance)
                :quote s49x2
                :aspect state))
        :aspect performance)
    :aspect performance)

Document-level relations among its own nodes: (document-creation-time :after s49x) (s49x2 :before s49x2) (s49x2 :overlap s49x20) (s49x20 :overlap s49x21) (s49x21 :overlap s49x3) (s49x3 :before s49x4) (s49x4 :overlap s49x6) (s49x6 :after s49x7) (s49x7 :after s49x8) (s49x7 :overlap s49x17) (root :modal author) (author :full-affirmative s49x3) (author :full-affirmative s49a) (s49a :partial-affirmative s49x10) (author :partial-affirmative s49x20) (author :partial-affirmative s49a) (author :partial-affirmative s49x17) (author :partial-affirmative s49a) (s49a :partial-affirmative s49x12) (author :partial-affirmative s49x6) (author :partial-affirmative s49a) (author :partial-affirmative s49x5) (author :partial-affirmative s49a) (author :full-affirmative s49x2) (author :full-affirmative s49a) (author :full-affirmative s49x) (author :full-affirmative s49a) (author :full-affirmative s49x20) (s49a :partial-affirmative s49x6) (author :partial-affirmative s49x7) (author :partial-affirmative s49x8) (s49a :partial-affirmative s49x17) (author :partial-affirmative s49x4) (author :partial-affirmative s49x3)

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
