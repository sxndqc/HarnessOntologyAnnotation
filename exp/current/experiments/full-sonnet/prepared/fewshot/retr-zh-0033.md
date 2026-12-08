### Example 1 (chinese_umr-0007, sentence 13)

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

### Example 2 (chinese_umr-0002, sentence 20)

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

### Example 3 (chinese_umr-0018, sentence 1)

Sentence: 世界 中央 厨房 车队 加沙 遇袭 案 是 指 2024 年 4 月 1 日 晚 以色列 国防军 对 人道主义 组织 世界 中央 厨房 的 车队 连续 进行 的 3 次 无人机 空袭 事件 ， 当时 该 车队 正在 加沙 地带 中部 城市 代尔拜莱赫 提供 人道 粮食 援助 。

(s1i2 / identity-91
    :ARG1 (s1x14 / 案
        :ARG1-of (s1i3 / identity-91
            :ARG2 (s1x15 / 遇袭-00
                :ARG0 (s1x16 / 车队
                    :possessor-of (s1i6 / international-organization
                        :name (s1n7 / name
                            :op1 "世界"
                            :op2 "中央"
                            :op3 "厨房")))
                :place (s1l / local-region
                    :name (s1n / name
                        :op1 "加沙"))
                :aspect performance)))
    :ARG2 (s1x4 / 事件
        :mod (s1x / 空袭-01
            :ARG0 (s1a / armed-organization
                :name (s1n3 / name
                    :op1 "国防军")
                :possessor-of (s1c / country
                    :name (s1n2 / name
                        :op1 "以色列")))
            :ARG1 (s1x2 / 车队
                :possessor-of (s1i4 / international-organization
                    :name (s1n4 / name
                        :op1 "世界"
                        :op2 "中央"
                        :op3 "厨房")
                    :ARG1-of (s1i5 / identity-91
                        :ARG2 (s1x6 / 组织
                            :mod (s1x7 / 人道主义)))))
            :instrument (s1x5 / 无人机)
            :frequency 3
            :manner (s1x3 / 连续)
            :temporal (s1t / temporal-quantity
                :year 2024
                :month 4
                :day 1
                :dayperiod (s1x8 / 晚))
            :temporal (s1x9 / 提供-01
                :ARG0 s1i4
                :ARG1 (s1x10 / 援助-01
                    :ARG1 (s1x11 / 粮食)
                    :mod (s1x12 / 人道)
                    :aspect process)
                :place (s1c2 / city
                    :name (s1n5 / name
                        :op1 "代尔拜莱赫")
                    :part (s1x13 / 中部
                        :part (s1l2 / local-region
                            :name (s1n6 / name
                                :op1 "加沙"
                                :op2 "地带"))))
                :aspect activity)
            :aspect performance
            :unit (s1x17 / 次)))
    :aspect state)

Document-level relations among its own nodes: (document-creation-time :before s1t) (s1t :contained s1x15) (s1x15 :overlap s1x) (s1x :overlap s1x9) (s1x9 :overlap s1x10) (root :modal author) (author :full-affirmative s1x9) (author :full-affirmative s1x) (author :full-affirmative s1x15) (author :full-affirmative s1x10) (author :full-affirmative s1i2) (author :full-affirmative s1i2)

### Example 4 (chinese_umr-0002, sentence 60)

Sentence: 多国 领导人 和 政府 表达 了 慰问 ， 包括 亚美尼亚 、 澳大利亚 、 亚塞拜然 、 比利时 、 加拿大 、 中国 、 法国 、 德国 、 希腊 、 匈牙利 、 印度 、 伊朗 、 以色列 、 日本 、 肯亚 、 马来西亚 、 荷兰 、 挪威 、 巴勒斯坦 、 菲律宾 、 俄罗斯 、 新加坡 、 西班牙 、 瑞典 和 美国 。

(s60a / and
    :op1 (s60x / 表达-01
        :ARG0 (s60a2 / and
            :op1 (s60x9 / 领导人
                :mod (s60x7 / 国
                    :quant (s60x10 / 多)))
            :op2 (s60x8 / 政府
                :mod s60x7))
        :ARG1 (s60x3 / 慰问-01
            :aspect performance)
        :aspect performance)
    :op2 (s60x2 / 包括-01
        :ARG1 (s60a3 / and
            :op1 (s60c / country
                :name (s60n / name
                    :op1 "亚美尼亚"))
            :op2 (s60c2 / country
                :name (s60n2 / name
                    :op1 "澳大利亚"))
            :op3 (s60c3 / country
                :name (s60n3 / name
                    :op1 "亚塞拜然"))
            :op4 (s60c4 / country
                :name (s60n4 / name
                    :op1 "比利时"))
            :op5 (s60c5 / country
                :name (s60n5 / name
                    :op1 "加拿大"))
            :op6 (s60c6 / country
                :name (s60n6 / name
                    :op1 "中国"))
            :op7 (s60c7 / country
                :name (s60n7 / name
                    :op1 "法国"))
            :op8 (s60c8 / country
                :name (s60n8 / name
                    :op1 "德国"))
            :op9 (s60c9 / country
                :name (s60n9 / name
                    :op1 "希腊"))
            :op10 (s60c10 / country
                :name (s60n10 / name
                    :op1 "匈牙利"))
            :op11 (s60c11 / country
                :name (s60n11 / name
                    :op1 "印度"))
            :op12 (s60c12 / country
                :name (s60n12 / name
                    :op1 "伊朗"))
            :op13 (s60c13 / country
                :name (s60n13 / name
                    :op1 "以色列"))
            :op14 (s60c14 / country
                :name (s60n14 / name
                    :op1 "日本"))
            :op15 (s60c15 / country
                :name (s60n15 / name
                    :op1 "肯亚"))
            :op16 (s60c16 / country
                :name (s60n16 / name
                    :op1 "马来西亚"))
            :op17 (s60c17 / country
                :name (s60n17 / name
                    :op1 "荷兰"))
            :op18 (s60c18 / country
                :name (s60n18 / name
                    :op1 "挪威"))
            :op19 (s60c19 / country
                :name (s60n19 / name
                    :op1 "巴勒斯坦"))
            :op20 (s60c20 / country
                :name (s60n20 / name
                    :op1 "菲律宾"))
            :op21 (s60c21 / country
                :name (s60n21 / name
                    :op1 "俄罗斯"))
            :op22 (s60c22 / country
                :name (s60n22 / name
                    :op1 "新加坡"))
            :op23 (s60c23 / country
                :name (s60n23 / name
                    :op1 "西班牙"))
            :op24 (s60c24 / country
                :name (s60n24 / name
                    :op1 "瑞典"))
            :op25 (s60c25 / country
                :name (s60n25 / name
                    :op1 "美国")))
        :aspect state))

Document-level relations among its own nodes: (document-creation-time :before s60x) (s60x :overlap s60x2) (root :modal author) (author :full-affirmative s60x3) (author :full-affirmative s60x) (author :full-affirmative s60x2)

### Example 5 (chinese_umr-0002, sentence 26)

Sentence: 《 纽约时报 》 发表 的 简易 爆炸 装置 残片 图片 显示 炸弹 的 炸药 藏于 轻量级 金属 容器 中 ， 藏 在 黑色 夹克衫 或 蓝色 背包 中 。

(s26x / 显示-01
    :ARG0 (s26x2 / 图片
        :ARG1-of (s26x4 / 发表-01
            :ARG0 (s26n / newspaper
                :name (s26n2 / name
                    :op1 "《"
                    :op2 "纽约时报"
                    :op3 "》"))
            :aspect performance)
        :mod (s26x5 / 残片
            :part (s26x6 / 装置
                :ARG0-of (s26x7 / 爆炸-01
                    :aspect process)
                :mod (s26x8 / 简易))))
    :ARG1 (s26x3 / 藏-01
        :ARG1 (s26x9 / 炸药
            :part-of (s26x10 / 炸弹))
        :aspect state
        :place (s26x21 / 中
            :op1 (s26x11 / 容器
                :ARG1-of (s26x12 / 藏-01
                    :aspect performance
                    :place (s26o / or
                        :op1 (s26x16 / 中
                            :op1 (s26x17 / 夹克衫
                                :mod (s26x18 / 黑色)))
                        :op2 (s26x13 / 中
                            :op1 (s26x14 / 背包
                                :mod (s26x15 / 蓝色)))))
                :mod (s26x19 / 轻量级)
                :material (s26x20 / 金属))))
    :aspect performance)

Document-level relations among its own nodes: (document-creation-time :before s26x) (s26x :overlap s26x4) (s26x4 :before s26x7) (s26x :before s26x3) (s26x3 :overlap s26x12) (root :modal author) (author :full-affirmative s26x4) (author :full-affirmative s26x7) (author :full-affirmative s26x14) (author :full-affirmative s26x3) (author :full-affirmative s26x) (author :full-affirmative s26x12)

### Example 6 (chinese_umr-0018, sentence 8)

Sentence: 事发 前 3 天 ， 参与 审理 南非 诉 以色列 犯下 种族 灭绝 罪 的 联合国 国际法院 法官 一致 通过 临时 裁决 ， 要求 以色列 必须 保证 救援 物资 能够 不受 任何 阻碍 地 进入 加沙 ， 保证 加沙 地带 的 基本 生活 所需 水电 供应 ， 并 展开 人道主义 救援 。

(s8a2 / and
    :op1 (s8x / 通过-01
        :ARG0 (s8x22 / 法官
            :ARG3-of (s8h / have-org-role-92
                :ARG2 (s8i2 / international-organization
                    :name (s8n5 / name
                        :op1 "联合国"
                        :op2 "国际法院")))
            :ARG0-of (s8x23 / 参与-01
                :ARG1 (s8x24 / 审理-01
                    :ARG1 (s8x25 / 诉-00
                        :ARG0 (s8c / country
                            :name (s8n3 / name
                                :op1 "南非"))
                        :ARG1 (s8c2 / country
                            :name (s8n4 / name
                                :op1 "以色列"))
                        :ARG2 (s8x7 / 犯下-01
                            :ARG0 s8c2
                            :ARG1 (s8x26 / 罪
                                :mod (s8x27 / 灭绝-01
                                    :ARG1 (s8x28 / 种族)
                                    :aspect performance))
                            :aspect performance)
                        :aspect performance)
                    :aspect performance)
                :aspect performance))
        :ARG1 (s8x21 / 裁决-01
            :aspect performance)
        :mod (s8x31 / 一致)
        :aspect performance)
    :op2 (s8x30 / 要求-02
        :ARG0 s8x22
        :ARG1 s8c2
        :ARG2 (s8a / and
            :op1 (s8x11 / 保证-01
                :ARG1 (s8x12 / 进入-01
                    :ARG0 (s8x16 / 物资
                        :mod (s8x17 / 救援-01
                            :aspect performance))
                    :ARG1 (s8l / local-region
                        :name (s8n2 / name
                            :op1 "加沙"))
                    :ARG1-of (s8x14 / 阻碍-01
                        :mod (s8x15 / 任何)
                        :polarity -
                        :aspect performance)
                    :aspect performance)
                :aspect state)
            :op2 (s8x5 / 保证-01
                :ARG1 (s8x6 / 供应-01
                    :ARG1 (s8x8 / 水电
                        :ARG1-of (s8x9 / 需-01
                            :ARG0 (s8x10 / 生活
                                :mod (s8x13 / 基本))
                            :aspect state))
                    :ARG2 s8l
                    :aspect activity)
                :aspect state)
            :op3 (s8x2 / 展开-01
                :ARG1 (s8x3 / 救援-01
                    :mod (s8x4 / 人道主义))
                :aspect activity))
        :aspect performance)
    :temporal (s8t / temporal-quantity
        :quant 3
        :unit (s8x19 / 天)
        :mod (s8x18 / 前
            :op1 (s8x20 / 事发-01)
            :aspect performance)))

Document-level relations among its own nodes: (s8x23 :overlap s8x24) (s8x30 :after s8x11) (s8x11 :overlap s8x17) (s8x11 :after s8x12) (s8x11 :overlap s8x5) (s8x5 :overlap s8x9) (s8x5 :after s8x6) (s8x5 :overlap s8x2) (s8x2 :overlap s8x3) (s8t :before s8x23) (s8x24 :before s8x25) (s8x25 :before s8x7) (s8x7 :overlap s8x27) (s8x :overlap s8x21) (s8x21 :overlap s8x30) (document-creation-time :before s8x20) (s8t :contained s8x) (root :modal author) (author :full-affirmative s8x27) (author :full-affirmative s8x7) (author :full-affirmative s8x25) (author :full-affirmative s8x24) (author :full-affirmative s8x23) (author :full-affirmative s8x21) (author :full-affirmative s8x) (author :full-affirmative s8x17) (author :full-negative s8x14) (author :full-affirmative s8x12) (author :full-affirmative s8x11) (author :full-affirmative s8x9) (author :full-affirmative s8x6) (author :full-affirmative s8x5) (author :full-affirmative s8x2) (author :full-affirmative s8x30) (author :full-affirmative s8x18) (root :modal author)

### Example 7 (chinese_umr-0002, sentence 7)

Sentence: 警方 声称 23 人 在 爆炸 中 身亡 ， 另有 包括 儿童 在内 59 人 受伤 。

(s7x / 声称-01
    :ARG0 (s7x2 / 警方)
    :ARG1 (s7a / and
        :op1 (s7x3 / 身亡-01
            :ARG0 (s7x4 / 人
                :quant 23)
            :reason (s7x5 / 爆炸-01)
            :aspect performance)
        :op2 (s7x6 / 受伤-01
            :ARG0 (s7x7 / 人
                :quant 59
                :ARG0-of (s7x8 / 包括-01
                    :ARG1 (s7x9 / 儿童)
                    :aspect state))
            :aspect performance))
    :aspect performance)

Document-level relations among its own nodes: (s7x :before s7x3) (s7x3 :before s7x5) (s7x :before s7x6) (s7x6 :overlap s7x8) (root :modal author) (author :full-affirmative s7x3) (author :full-affirmative s7x8) (author :full-affirmative s7x6) (author :full-affirmative s7x)

### Example 8 (chinese_umr-0018, sentence 21)

Sentence: 调查 报导 组织 啤令猫 进行 影像 分析 并 报导 这次 空袭 具有 “ 以色列 的 精准 空袭 的 特征 ” ， 第一次 空袭 的 全球 定位 坐标 是 北纬 31.4118 ° 东经 34.3231 ° [ 坐标 1 ] ， 第二次 是 北纬 31.4168 ° 东经 34.3290 ° [ 坐标 2 ] ， 而 第三次 是 北纬 31.4005 ° 东经 34.3115 ° [ 坐标 3 ] 。

(s21a / and
    :op1 (s21x2 / 分析-01
        :ARG0 (s21o2 / organization
            :name (s21n2 / name
                :op1 "啤令猫")
            :ARG1-of (s21i2 / identity-91
                :ARG2 (s21x7 / 组织
                    :mod (s21a2 / and
                        :op1 (s21x8 / 调查-01
                            :aspect process)
                        :op2 (s21x9 / 报导-01
                            :aspect process)))))
        :ARG1 (s21x3 / 影像)
        :aspect performance)
    :op2 (s21x4 / 报导-01
        :ARG0 s21o2
        :ARG1 (s21e / exist-91
            :ARG1 (s21x / 空袭-01
                :mod (s21x5 / 这次)
                :ARG2-of (s21i3 / include-91
                    :ARG1 (s21a3 / and
                        :op1 (s21x12 / 空袭-01
                            :ord (s21o / ordinal-entity
                                :value 1)
                            :place (s21g / geographical-coordinate-entity
                                :lat 31.4118
                                :long 34.3231)
                            :aspect performance)
                        :op2 (s21i5 / implicit-predicate
                            :ord (s21o3 / ordinal-entity
                                :value 2)
                            :place (s21g2 / geographical-coordinate-entity
                                :lat 31.4168
                                :long 34.3290)
                            :aspect performance)
                        :op3 (s21i6 / implicit-predicate
                            :ord (s21o4 / ordinal-entity
                                :value 3)
                            :place (s21g3 / geographical-coordinate-entity
                                :lat 31.4005
                                :long 34.3115)
                            :aspect performance)))
                :aspect performance)
            :ARG2 (s21x6 / 特征
                :possessor-of (s21c2 / country
                    :name (s21n / name
                        :op1 "以色列"))
                :ARG1-of (s21i4 / identity-91
                    :ARG2 (s21x10 / 空袭-01
                        :manner (s21x11 / 精准)
                        :aspect process))))
        :aspect performance))

Document-level relations among its own nodes: (s21x2 :after s21x4) (s21x2 :before s21x) (s21x :overlap s21e) (document-creation-time :overlap s21x8) (s21x8 :overlap s21x9) (s21x9 :overlap s21x2) (s21x :overlap s21x12) (s21x :overlap s21i5) (s21x :overlap s21i6) (s21x :overlap s21x10) (root :modal author) (author :full-affirmative s21x8) (author :full-affirmative s21x9) (author :full-affirmative s21x2) (author :full-affirmative s21x12) (author :full-affirmative s21i5) (author :full-affirmative s21i6) (author :full-affirmative s21x) (author :full-affirmative s21x10) (author :full-affirmative s21x4) (root :modal author)

### Example 9 (chinese_umr-0018, sentence 28)

Sentence: 澳大利亚 籍 的 人道 工作者 家属 要求 调查 事件 是否 涉及 战争 罪行 ， 美加 籍 的 人道 工作者 家属 则 拒绝 接受 以色列 的 道歉 ， 他们 要求 展开 独立 调查 并 要求 美国 停止 为 以色列 提供 武器 。

(s28a / and
    :op1 (s28x / 要求-01
        :ARG0 (s28f / 家属
            :possessor-of (s28w / 工作者
                :mod (s28h / 人道)
                :mod (s28n6 / nationality
                    :name (s28n / name
                        :op1 "澳大利亚"))))
        :ARG1 (s28i / 调查-01
            :ARG1 (s28t / truth-value
                :polarity-of (s28x3 / 涉及-01
                    :ARG0 (s28x4 / 事件)
                    :ARG1 (s28x6 / 罪行
                        :mod (s28x7 / 战争))
                    :aspect state))
            :aspect performance)
        :aspect performance)
    :op2 (s28a5 / and
        :op1 (s28x5 / 拒绝-01
            :ARG0 (s28x10 / 家属
                :possessor-of (s28x11 / 工作者
                    :mod (s28x12 / 人道)
                    :mod (s28a3 / and
                        :op1 (s28n3 / nationality
                            :name (s28n7 / name
                                :op1 "美国"))
                        :op2 (s28n8 / nationality
                            :name (s28n9 / name
                                :op1 "加拿大")))))
            :ARG1 (s28x8 / 接受-01
                :ARG0 (s28x9 / 道歉-01
                    :ARG0 (s28c / country
                        :name (s28n2 / name
                            :op1 "以色列"))
                    :aspect performance)
                :aspect performance)
            :aspect performance)
        :op2 (s28a2 / and
            :op1 (s28x19 / 要求-02
                :ARG0 s28x10
                :ARG2 (s28x16 / 展开-01
                    :ARG1 (s28x17 / 调查-01
                        :mod (s28x18 / 独立))
                    :aspect activity)
                :aspect performance)
            :op2 (s28x2 / 要求-02
                :ARG0 s28x10
                :ARG1 (s28c2 / country
                    :name (s28n5 / name
                        :op1 "美国"))
                :ARG2 (s28x13 / 停止-01
                    :ARG0 s28c2
                    :ARG1 (s28x14 / 提供-01
                        :ARG1 (s28x15 / 武器)
                        :ARG2 (s28c3 / country
                            :name (s28n4 / name
                                :op1 "以色列"))
                        :aspect habitual)
                    :aspect performance)
                :aspect performance))))

Document-level relations among its own nodes: (document-creation-time :before s28x) (s28x :before s28x3) (document-creation-time :before s28x5) (s28x5 :overlap s28x8) (s28x8 :before s28x9) (s28x :after s28i) (s28x19 :after s28x16) (s28x16 :overlap s28x17) (s28x19 :overlap s28x2) (s28x5 :overlap s28x19) (s28x2 :after s28x13) (s28x13 :overlap s28x14) (root :modal author) (author :full-affirmative s28x3) (author :full-affirmative s28i) (author :full-affirmative s28x) (author :full-affirmative s28x9) (author :full-affirmative s28x8) (author :full-affirmative s28x5) (author :full-affirmative s28x16) (author :full-affirmative s28x19) (author :full-affirmative s28x14) (author :full-affirmative s28x13) (author :full-affirmative s28x2) (root :modal author)

### Example 10 (chinese_umr-0004, sentence 38)

Sentence: 这集 的 初稿 与 最终 的 剧本 有 不少 出入 。

(s38h / have-91
    :ARG0 (s38a / and
        :op1 (s38x3 / 稿
            :part-of (s38x5 / 集
                :mod (s38x6 / 这))
            :ord (s38o / ordinal-entity
                :value 1))
        :op2 (s38x7 / 剧本
            :mod (s38x8 / 最终)))
    :ARG1 (s38x / 出入
        :quant (s38x2 / 不少))
    :aspect state)

Document-level relations among its own nodes: (document-creation-time :before s38h) (root :modal author) (author :full-affirmative s38h)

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
