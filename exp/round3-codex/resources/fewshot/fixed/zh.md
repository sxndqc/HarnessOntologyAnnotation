Sentences chosen to cover the main kinds of construction (12), then a whole short document.
### Example (chinese_umr-0004, sentence 37)

```
Words: 为此 ， 雷娜 特意 观看 一些 旧时 的 怪兽 电影 ， 其中 包括 1931 年 上映 的 《 科学 怪人 》 ， 这 也 使 她 最终 把 这 集以 大 萧条 为 时代背景 。

# sentence level graph:
(s37x / 观看-01
    :ARG0 (s37i2 / individual-person
        :name (s37n / name
            :op1 "雷娜"))
    :ARG1 (s37x3 / 电影
        :mod (s37x4 / 怪兽)
        :temporal (s37x5 / 旧时)
        :quant (s37x6 / 一些)
        :ARG0-of (s37x7 / 包括-01
            :ARG1 (s37w / work-of-art
                :name (s37n2 / name
                    :op1 "科学"
                    :op2 "怪人")
                :ARG1-of (s37x8 / 上映-01
                    :temporal (s37d / date-entity
                        :year 1931)
                    :aspect performance))
            :aspect state))
    :reason (s37t / thing
        :refer-person 3rd
        :refer-number singular)
    :manner (s37x2 / 特意)
    :aspect habitual
    :cause-of (s37x9 / 为-02
        :ARG0 s37i2
        :ARG1 (s37x10 / 背景
            :mod (s37x11 / 时代)
            :possessor (s37x14 / 集
                :mod (s37x15 / 这)))
        :ARG2 (s37d2 / date-entity
            :era (s37x12 / 大萧条))
        :temporal (s37x13 / 最终)
        :aspect state))

# document level annotation (this sentence's part):
(s37s0 / sentence
    :temporal ((document-creation-time :before s37x)
        (s37x :overlap s37x7)
        (s37x :before s37x8)
        (s36x :after s37x))
    :modal ((root :modal author)
        (author :full-affirmative s37x8)
        (author :full-affirmative s37x7)
        (author :full-affirmative s37x)
        (author :full-affirmative s37x9))
    :coref ((s36x13 :same-event s37t)
        (s36x4 :same-entity s37x14)))
```

### Example (chinese_umr-0016, sentence 12)

```
Words: 港府 形容 香港 的 雨势 是 “ 五百 年 一 遇 ” ， 即 按照 过往 的 记载 雨量 ， 每年 达到 如此 雨势 的 概率 在 千分之二 ， 难 以 大幅 提早 应对 。

# sentence level graph:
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

# document level annotation (this sentence's part):
(s12s0 / sentence
	:temporal ((document-creation-time :before s12x)
		(present-reference :overlap s12e)
		(present-reference :overlap s12x6)
		(s12x :overlap s12x11)
		(s12x :before s12x13)
		(s12x13 :before s12x2))
	:modal ((root :modal author)
		(author :full-affirmative s12e)
		(author :full-affirmative s12x)
		(author :full-affirmative s12x11)
		(author :full-negative s12x2)
		(root :modal author)))
```

### Example (chinese_umr-0004, sentence 1)

```
Words: 《 戴 立克 的 进化 》 是 英国 科幻 电视剧 《 异世 奇人 》 系列 3 的 第 5 集 ， 于 2007 年 4 月 28 日 在 BBC One 播放 。

# sentence level graph:
(s1a / and
    :op1 (s1i4 / identity-91
        :ARG1 (s1s / show
            :name (s1n / name
                :op1 "戴"
                :op2 "立克"
                :op3 "的"
                :op4 "进化"))
        :ARG2 (s1x2 / 集
            :part (s1x3 / 系列
                :part (s1s2 / show
                    :name (s1n3 / name
                        :op1 "异世"
                        :op2 "奇人")
                    :ARG1-of (s1i3 / identity-91
                        :ARG2 (s1x4 / 电视剧
                            :topic (s1x5 / 科幻)
                            :place (s1c / country
                                :name (s1n2 / name
                                    :op1 "英国")))
                        :aspect state))
                :ord (s1o / ordinal-entity
                    :value 3))
            :ord (s1o2 / ordinal-entity
                :value 5))
        :aspect state)
    :op2 (s1x / 播放-01
        :ARG0 (s1c2 / company
            :name (s1n4 / name
                :op1 "BBC"
                :op2 "One"))
        :ARG1 s1s
        :aspect performance
        :temporal (s1d / date-entity
            :year 2007
            :month 4
            :day 28)))

# document level annotation (this sentence's part):
(s1s0 / sentence
    :temporal ((document-creation-time :before s1d)
        (s1i4 :overlap s1x)
        (s1x :overlap s1d))
    :modal ((root :modal author)
        (author :full-affirmative s1i3)
        (author :full-affirmative s1x)))
```

### Example (chinese_umr-0016, sentence 7)

```
Words: 天文台 在 星期四 晚 十一 时 至 午夜 录得 158.1 毫米 的 每 小时 雨量 ， 创下 1884 年 有 纪录 以来 的 最高 。

# sentence level graph:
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

# document level annotation (this sentence's part):
(s7s0 / sentence
	:temporal ((document-creation-time :before s7r)
		(s7r :contained s7x)
		(s7x :before s7h2))
	:modal ((root :modal author)
		(author :full-affirmative s7x)
		(root :modal author)))
```

### Example (chinese_umr-0001, sentence 24)

```
Words: 不过 内容 虽然 荒诞不经 ， 世界 新闻 周报 的 新闻 内容 仍然 严格 遵循 新闻 报导 格式 ， 有 报导 日期 、 新闻 来源 、 专家 说法 等等 新闻 常见 用语 。

# sentence level graph:
(s24b / but-91
    :ARG1 (s24h / have-mod-91
        :ARG1 (s24x / 内容)
        :ARG2 (s24x2 / 荒诞不经)
        :aspect state)
    :ARG2 (s24x3 / 遵循-01
        :ARG0 (s24x4 / 内容
            :part-of (s24x5 / 新闻
                :part-of (s24n2 / newspaper
                    :name (s24n / name
                        :op1 "世界"
                        :op2 "新闻"
                        :op3 "周报"))))
        :ARG1 (s24x7 / 格式
            :manner-of (s24x8 / 报导-01
                :ARG1 (s24x9 / 新闻)
                :aspect process)
            :ARG0-of (s24x10 / 有-03
                :ARG0-of (s24x11 / 用语
                    :ARG0-of (s24x12 / 常见-01
                        :aspect state)
                    :topic (s24x13 / 新闻)
                    :example (s24a / and
                        :op1 (s24x14 / 日期
                            :temporal-of (s24x15 / 报导-01
                                :aspect process))
                        :op2 (s24x16 / 来源
                            :source-of (s24x17 / 新闻))
                        :op3 (s24x18 / 说法
                            :source (s24x19 / 专家))))
                :aspect state))
        :manner (s24x6 / 严格)
        :aspect performance))

# document level annotation (this sentence's part):
(s24s0 / sentence
    :temporal ((document-creation-time :before s24x3)
        (s24x3 :overlap s24x10)
        (s24x10 :overlap s24x12))
    :modal ((root :modal author)
        (author :full-affirmative s24h)
        (author :full-affirmative s24x8)
        (author :full-affirmative s24x12)
        (author :full-affirmative s24x15)
        (author :full-affirmative s24x10)
        (author :full-affirmative s24x3))
    :coref ((s23x6 :same-entity s24n2)))
```

### Example (chinese_umr-0002, sentence 44)

```
Words: 女王 伊丽莎白 二世 向 受 这起 “ 可怕 事件 ” 影响 的 人们 表达 她 “ 最 深切 的 同情 ” 。

# sentence level graph:
(s44x / 表达-01
    :ARG0 (s44i2 / individual-person
        :name (s44n / name
            :op1 "伊丽莎白"
            :op2 "二世")
        :ARG1 (s44h / have-org-role-91
            :ARG3 (s44x9 / 女王)))
    :ARG1 (s44x2 / 同情-01
        :ARG0 s44i2
        :manner (s44x3 / 深切
            :degree intensifier)
        :aspect state
        :quote s44x)
    :affectee (s44x4 / 人
        :refer-number plural
        :ARG1-of (s44x5 / 影响-01
            :ARG0 (s44x6 / 事件
                :mod (s44x7 / 可怕)
                :mod (s44x8 / 这起))
            :aspect performance
            :quote s44x))
    :aspect performance)

# document level annotation (this sentence's part):
(s44s0 / sentence
    :temporal ((document-creation-time :before s44x)
        (s44x :overlap s44x2)
        (s44x2 :before s44x5))
    :modal ((root :modal author)
        (s44i2 :full-affirmative s44x2)
        (author :full-affirmative s44x5)
        (author :full-affirmative s44i2)
        (author :full-affirmative s44x)
        (author :full-affirmative s44i2))
    :coref ((s3x :same-event s44x6)))
```

### Example (chinese_umr-0008, sentence 3)

```
Words: 1851 年 ， 联邦 国会 授权 发行 银质 3 美分 硬币 ， 以便 人们 今后 在 购买 3 美分 邮票 时 不 再 需要 使用 很 不得人心 的 铜质 分币 。

# sentence level graph:
(s3x / 授权-01
	:ARG0 (s3g / government-organization
		:name (s3n / name
			:op1 "联邦"
			:op2 "国会"))
	:ARG1 (s3x2 / 发行-01
		:ARG1 (s3x3 / 硬币
			:unit (s3x4 / 美分)
			:quant 3
			:material (s3x15 / 银质))
		:aspect performance)
	:aspect performance
	:time (s3d / date-entity
		:year 1851)
	:purpose (s3x10 / 需要-01
		:ARG0 (s3x5 / 人们)
		:ARG1 (s3x14 / 使用-01
			:ARG1 (s3x7 / 分币
				:material (s3x12 / 铜质)
				:mod (s3x13 / 不得人心))
			:aspect endeavor
			:temporal (s3x6 / 时
				:op1 (s3x9 / 购买-01
					:ARG0 s3x5
					:ARG1 (s3x19 / 邮票
						:quant 3
						:unit (s3x20 / 美分))
					:temporal (s3x16 / 今后)
					:aspect activity)))))

# document level annotation (this sentence's part):
(s3s0 / sentence
	:temporal ((s3x :after s3x14)
		(document-creation-time :after s3x)
		(s3x6 :overlap s3x14)
		(s3x :after s3x2)
		(s3x :after s3x9)
		(s3x9 :overlap s3x14))
	:modal ((author :full-affirmative s3x)
		(author :full-negative s3x14)
		(root :modal author)
		(author :full-affirmative s3x2)
		(author :full-affirmative s3x)
		(author :neutral-affirmative s3x9)
		(author :partial-affirmative s3x9)))
```

### Example (chinese_umr-0018, sentence 10)

```
Words: 据 联合国 观察员 报告 ， 加沙 已经 有 31 人 因为 营养 不 良 或 脱水 而 死亡 ， 其中 27 人 为 儿童 。

# sentence level graph:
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

# document level annotation (this sentence's part):
(s10s0 / sentence
	:temporal ((document-creation-time :before s10x11)
		(s10x11 :before s10x3)
		(s10x3 :overlap s10x2)
		(s10x2 :after s10x))
	:modal ((root :modal author)
		(author :full-affirmative s10i4)
		(author :full-affirmative s10x)
		(author :full-affirmative s10x11)
		(root :modal author)))
```

### Example (chinese_umr-0011, sentence 22)

```
Words: 其他 有名 的 贞孝 节烈 牌坊 包括 位于 台中市 大甲区 的 林氏 贞孝坊 ， 和 位于 台北市 二二八 和平 纪念 公园 内 的 黄氏 节孝坊 。

# sentence level graph:
(s22h / have-example-91
	:ARG1 (s22i2 / implicit-predicate)
	:ARG2 (s22x / 包括-01
		:ARG0 (s22x5 / 牌坊
			:mod (s22x6 / 其他)
			:mod (s22x7 / 有名)
			:mod (s22x8 / 节烈)
			:mod (s22x9 / 贞孝))
		:ARG1 (s22a / and
			:op1 (s22x4 / 贞孝坊
				:mod (s22i3 / individual-person
					:name (s22n5 / name
						:op1 "林氏"))
				:place (s22d / district
					:name (s22n4 / name
						:op1 "大甲区")
					:part-of (s22c2 / city
						:name (s22n3 / name
							:op1 "台中市"))))
			:op2 (s22x2 / 节孝坊
				:mod (s22i4 / individual-person
					:name (s22n6 / name
						:op1 "黄氏"))
				:place (s22p / park
					:name (s22n2 / name
						:op1 "二二八和平纪念公园")
					:direction (s22x3 / 内)
					:part-of (s22c / city
						:name (s22n / name
							:op1 "台北市")))))
		:aspect state))

# document level annotation (this sentence's part):
(s22s0 / sentence
	:temporal ((document-creation-time :overlap s22x))
	:modal ((root :modal author)
		(author :full-affirmative s22x))
	:coref ((s21x19 :same-entity s22i2)
		(s22x5 :subset-of s22x4)
		(s22x5 :subset-of s22x2)))
```

### Example (chinese_umr-0013, sentence 9)

```
Words: 中国 国民党 籍 花莲 县 立法 委员 傅崐萁 于 4 月 5 日 在 Facebook 上 贴 出 自家 灾情 状况 ， 屋中 物品 散落 一 地 ， 他 只好 与 妻子 花莲 县长 徐榛蔚 外宿 。

# sentence level graph:
(s9a / and
	:op1 (s9x / 贴出-01
		:ARG0 (s9i / individual-person
			:name (s9n / name
				:op1 "傅崐萁")
			:ARG1-of (s9h / have-org-role-91
				:ARG2 (s9x5 / 委员
					:ARG0 (s9p / political-party
						:name (s9n2 / name
							:op1 "国民党")
						:part-of (s9x3 / 中国))
					:place (s9c / county
						:name (s9n3 / name
							:op1 "花莲"))
					:mod (s9x4 / 立法))
				:aspect state))
		:ARG1 (s9s / 状况
			:mod (s9d / 灾情))
		:place (s9l / platform
			:name (s9n4 / name
				:op1 "Facebook"))
		:time (s9d2 / date-entity
			:month 4
			:day 5)
		:aspect performance)
	:op2 (s9x2 / 外宿-01
		:ARG0 s9i
		:ARG1 (s9i2 / individual-person
			:name (s9n5 / name
				:op1 "徐榛蔚")
			:ARG1-of (s9h2 / have-org-role-91
				:ARG2 (s9r2 / 县长
					:part-of s9c))
			:ARG1-of (s9h3 / have-rel-role-91
				:ARG2 s9i
				:ARG4 (s9x10 / 妻子)))
		:reason (s9e / 散落-01
			:ARG1 (s9t / thing
				:place (s9x7 / 中
					:op1 (s9x8 / 屋)))
			:place (s9x6 / 一地)
			:aspect performance)
		:aspect performance))

# document level annotation (this sentence's part):
(s9s0 / sentence
	:temporal ((s9e :after s9x)
		(s9e :after s9x2)
		(document-creation-time :before s9x)
		(s9x :after s9x2))
	:modal ((root :modal author)
		(author :full-affirmative s9x)
		(author :full-affirmative s9h)
		(author :full-affirmative s9e)
		(author :full-affirmative s9x2)
		(author :full-affirmative s9x2)))
```

### Example (chinese_umr-0003, sentence 21)

```
Words: 该台 的 加西 温哥华 总部 于 2006 年 2 月 联同 新 时代 电视 从 温哥华 市 百老汇 西街 的 旧址 迁至 同属 新 时代 集团 的 列治文 时代坊 商场 ， 全面 采用 了 数码制式 的 摄影 用具 。

# sentence level graph:
(s21a / and
    :op1 (s21x / 迁至-01
        :ARG1 (s21x2 / 总部
            :place (s21c / city
                :name (s21n / name
                    :op1 "温哥华")
                :place (s21c2 / country-region
                    :name (s21n2 / name
                        :op1 "加西")))
            :possessor (s21x3 / 该台))
        :ARG2 (s21b / building
            :name (s21n4 / name
                :op1 "列治文"
                :op2 "时代坊"
                :op3 "商场"))
        :companion (s21c3 / company
            :name (s21n3 / name
                :op1 "新"
                :op2 "时代"
                :op3 "电视")
            :ARG1-of (s21x4 / 属-02
                :ARG0 (s21c4 / company
                    :name (s21n5 / name
                        :op1 "新"
                        :op2 "时代"
                        :op3 "集团"))
                :aspect state
                :mod (s21x5 / 同)))
        :temporal (s21d / date-entity
            :year 2006
            :month 2)
        :source (s21x6 / 旧址
            :place (s21r / road
                :name (s21n6 / name
                    :op1 "百老汇"
                    :op2 "西街")
                :place (s21c5 / city
                    :name (s21n7 / name
                        :op1 "温哥华"
                        :op2 "市"))))
        :aspect performance)
    :op2 (s21x7 / 采用-01
        :ARG1 (s21x8 / 用具
            :instrument-of (s21x9 / 摄影)
            :mod (s21x10 / 数码制式))
        :mod (s21x11 / 全面)
        :aspect performance))

# document level annotation (this sentence's part):
(s21s0 / sentence
    :temporal ((s21d :overlap s21x)
        (s21x :overlap s21x4)
        (s21x :overlap s21x7)
        (document-creation-time :before s21d))
    :modal ((root :modal author)
        (author :full-affirmative s21x4)
        (author :full-affirmative s21x)
        (author :full-affirmative s21x7))
    :coref ((s20c :same-entity s21x3)
        (s16c :same-entity s21c4)
        (s18c4 :same-entity s21c3)))
```

### Example (chinese_umr-0015, sentence 2)

```
Words: 面对 首次 在 严寒 环境 返校 的 学生 ， 有 学校 强制 学生 寒潮 下 穿 校服 ， 引发 广泛 关注 。

# sentence level graph:
(s2a / and
	:op1 (s2x21 / 强制-01
		:ARG0 (s2x4 / 学校
			:quant (s2x2 / 有))
		:ARG1 s2x20
		:ARG2 (s2x8 / 穿-01
			:ARG1 (s2x9 / 校服)
			:aspect state)
		:aspect performance
		:force (s2x7 / 寒潮))
	:op2 (s2x15 / 引发-01
		:ARG1 (s2x10 / 关注-01
			:extent (s2x3 / 广泛)
			:aspect performance)
		:aspect performance)
	:condition (s2x / 面对-01
		:ARG1 (s2x20 / 学生
			:ARG0-of (s2x14 / 返校-01
				:place (s2x17 / 环境
					:mod (s2x18 / 寒
						:extent (s2x19 / 严)))
				:aspect performance)
			:unit (s2x12 / 次
				:ord (s2x13 / 首)))
		:aspect process))

# document level annotation (this sentence's part):
(s2s0 / sentence
	:temporal ((s2x21 :after s2x15)
		(s2x :depends-on s2x14)
		(s2x15 :depends-on s2x10))
	:modal ((author :full-affirmative s2x)
		(author :full-affirmative s2x8)
		(author :full-affirmative s2x21)
		(author :full-affirmative s2x10)
		(author :full-affirmative s2x15)
		(root :modal author)
		(author :full-affirmative s2x14)
		(author :full-affirmative s2x)
		(author :full-affirmative s2x14)))
```

### A whole short document (chinese_umr-0012, 8 sentences), with its document-level relations

### Sentence (chinese_umr-0012, sentence 1)

```
Words: 香港 中学 文凭 考试 （ DSE ） 今日 （ 4 月 21 日 ） 开考 ， 维基 新闻 访问 了 一位 二度 参加 DSE 的 考生 兼 维基人 ， 他 直言 重考 DSE 对 其 压力 很 大 ， 但 其 考入 香港 中文 大学 的 目标 随着 时间 的 推移 只会 愈发 坚定 。

# sentence level graph:
(s1a / and-91
	:op1 (s1x / 开考-01
		:ARG1 (s1x2 / 考试
			:name (s1n / name
				:op1 "香港"
				:op2 "中学"
				:op3 "文凭"
				:op4 "考试"
				:op5 "（DSE）"))
		:temporal (s1x22 / 今日
			:time (s1d / date-entity
				:month 4
				:day 21))
		:aspect performance)
	:op2 (s1x3 / 访问-01
		:ARG0 (s1n3 / newspaper
			:name (s1n4 / name
				:op1 "维基"
				:op2 "新闻"))
		:ARG1 (s1x6 / 人
			:ARG0-of (s1x7 / 参加-01
				:ARG1 s1x2
				:frequency 2
				:aspect performance)
			:mod (s1x12 / 维基人)
			:quant (s1x4 / 一)
			:unit (s1x5 / 位))
		:aspect performance)
	:op3 (s1x24 / 直言-01
		:ARG0 (s1x25 / 他
			:refer-person 3rd
			:refer-number singular)
		:ARG1 (s1b / but-91
			:op1 (s1x8 / 重考-01
				:ARG1 (s1t / test
					:name (s1n2 / name
						:op1 "DSE"))
				:cause-of (s1x9 / 压力
					:degree (s1x10 / 大)
					:affectee (s1x21 / 其
						:refer-person 3rd
						:refer-number singular))
				:aspect habitual)
			:op2 (s1x11 / 坚定-01
				:ARG1 (s1x13 / 目标
					:temporal (s1x14 / 推移-01
						:ARG1 (s1x15 / 时间)
						:aspect process)
					:mod (s1x17 / 考入-01
						:ARG1 (s1u / university
							:name (s1n5 / name
								:op1 "香港"
								:op2 "中文"
								:op3 "大学"))
						:aspect state)
					:possessor s1x21)
				:aspect state
				:mod (s1x16 / 只)))
		:aspect performance))

# document level annotation (this sentence's part):
(s1s0 / sentence
	:temporal ((document-creation-time :overlap s1x11)
		(document-creation-time :before s1x)
		(present-reference :depends-on s1x17))
	:modal ((root :modal author)
		(author :full-affirmative s1x7)
		(author :full-affirmative s1x8)
		(author :full-affirmative s1x14)
		(author :full-affirmative s1x17)
		(author :full-affirmative s1x)
		(author :full-affirmative s1x3)
		(author :full-affirmative s1x11)
		(author :full-affirmative s1x24)
		(author :full-affirmative s1x11))
	:coref ((s1x6 :same-entity s1x25)))
```

### Sentence (chinese_umr-0012, sentence 2)

```
Words: 阿耀 （ 化名 ） 对 维基 新闻 表示 ， 他 在 去年 的 DSE 中 有 一 科 发挥 失常 ， 无法 入读 他 希望 的 中大 ， 只能 入读 城大 一个 他 并 不 感兴趣 的 专业 ， 他 对此 感到 十分 痛苦 ， 最后 在 入学 一个 月 后 下定 决心 退学 重考 DSE 。

# sentence level graph:
(s2x / 表示-01
	:ARG0 (s2p / person
		:name (s2n / name
			:op1 "阿耀")
		:mod (s2a / 化名))
	:ARG1 (s2a2 / and
		:op1 (s2x2 / 发挥-01
			:ARG0 s2p
			:manner (s2x5 / 失常)
			:aspect performance
			:place (s2t2 / test
				:name (s2n4 / name
					:op1 "DSE")
				:temporal (s2x20 / 去年)
				:part-of (s2x3 / 科
					:quant 1)))
		:op2 (s2x6 / 入读-01
			:op1 (s2h / have-cause-91)
			:ARG0 s2p
			:ARG2 (s2u / university
				:name (s2n5 / name
					:op1 "中大"))
			:aspect performance
			:mod (s2x11 / 无法))
		:op3 (s2x21 / 入读-01
			:ARG1 (s2x7 / 专业
				:ARG1-of (s2x8 / 感兴趣-01
					:ARG0 s2p
					:polarity -
					:degree (s2f / full-affirmative)
					:aspect state)
				:part (s2u2 / university
					:name (s2n6 / name
						:op1 "城大"))
				:unit (s2x22 / 个)
				:quant (s2x23 / 一))
			:mod (s2x18 / 只能)
			:aspect performance)
		:op4 (s2x12 / 痛苦-01
			:ARG0 s2p
			:ARG1 (s2x9 / 此)
			:degree (s2x13 / 十分)
			:aspect state)
		:op5 (s2x14 / 退学-01
			:ARG0 s2p
			:temporal (s2x15 / 后
				:op1 (s2x16 / 入学-01
					:ARG0 s2p
					:temporal (s2x10 / 月
						:quant 1
						:unit (s2x17 / 个))
					:aspect performance))
			:purpose (s2x19 / 重考-01
				:ARG1 (s2x4 / DSE)
				:aspect process)
			:aspect performance
			:temporal (s2x24 / 最后)
			:mod (s2x25 / 下定决心)))
	:ARG2 (s2n2 / newspaper
		:name (s2n3 / name
			:op1 "维基"
			:op2 "新闻"))
	:aspect state)

# document level annotation (this sentence's part):
(s2s0 / sentence
	:temporal ((s2x14 :before s2x16)
		(s2x14 :after s2x19)
		(s2x6 :after s2x12)
		(s2x12 :after s2x14)
		(document-creation-time :before s2x)
		(s2x :before s2x2))
	:modal ((author :full-affirmative s2x14)
		(author :full-affirmative s2x)
		(root :modal author)
		(author :partial-negative s2x2)
		(author :full-negative s2x6)
		(author :full-affirmative s2x8)
		(author :full-affirmative s2x21)
		(author :full-affirmative s2x12)
		(author :full-affirmative s2x16)
		(author :full-affirmative s2x19)
		(author :full-affirmative s2x14)
		(author :full-affirmative s2x12))
	:coref ((s1x6 :same-entity s2p)))
```

### Sentence (chinese_umr-0012, sentence 3)

```
Words: 阿耀 直言 这 是 一个 痛苦 的 决定 ， 但 在 不 喜欢 的 学校 读 不 喜欢 的 专业 更 让 他 痛苦 ， 于是 ， 在 暑气 未 退 的 十月 ， 他 重新 加入 了 DSE 考生 的 队伍 。

# sentence level graph:
(s3c / consecutive
	:op1 (s3b2 / but-91
		:ARG1 (s3x16 / 直言-01
			:ARG0 (s3p / person
				:name (s3n / name
					:op1 "阿耀"))
			:ARG1 (s3i2 / identity-91
				:ARG1 (s3x20 / 这
					:refer-number singular)
				:ARG2 (s3x21 / 决定
					:quant (s3x23 / 一)
					:unit (s3x24 / 个)
					:cause-of (s3x17 / 痛苦-01)))
			:aspect performance)
		:ARG2 (s3x18 / 痛苦-01
			:ARG0 (s3x19 / 他
				:refer-person 3rd
				:refer-number singular)
			:cause (s3x22 / 读-01
				:ARG1 (s3x25 / 专业
					:ARG1-of (s3x26 / 喜欢-01
						:polarity -
						:aspect state))
				:place (s3x27 / 学校
					:ARG1-of (s3x28 / 喜欢-01
						:polarity -
						:aspect state))
				:aspect state)
			:aspect state
			:degree (s3x9 / 更)))
	:op2 (s3x / 加入-01
		:ARG0 s3x19
		:ARG1 (s3x3 / 队伍
			:mod (s3x4 / 考生
				:mod (s3d / DSE)))
		:ARG0-of (s3x2 / 重新-01)
		:aspect performance
		:temporal (s3m / month
			:time (s3x6 / 十月)
			:mod (s3x5 / 暑气
				:ARG1-of (s3x8 / 退-01
					:aspect performance)))))

# document level annotation (this sentence's part):
(s3s0 / sentence
	:temporal ((document-creation-time :overlap s3x18)
		(document-creation-time :depends-on s3x16)
		(document-creation-time :overlap s3x28)
		(document-creation-time :before s3x)
		(document-creation-time :depends-on s3x8))
	:modal ((root :modal author)
		(author :full-affirmative s3x16)
		(author :full-affirmative s3x18)
		(author :full-affirmative s3x)
		(author :full-affirmative s3x26)
		(author :full-affirmative s3x28)
		(author :full-affirmative s3x22)
		(author :full-negative s3x8)
		(author :full-negative s3x8)))
```

### Sentence (chinese_umr-0012, sentence 4)

```
Words: 提到 坚持 的 原因 ， 阿耀 表示 许多 人 ， 无论 是 在 城大 时 的 同学 还是 在 中大 的 朋友 ， 都 给 了 他 莫大 的 鼓励 和 支持 ， 但 一些 中学 时代 的 老师 听闻 此事 时 感到 错愕 和 不解 ， 对此 阿耀 表示 ： “ 人生 这场 游戏 要 有 大起大落 才 好玩 。”

# sentence level graph:
(s4b / but-91
	:ARG1 (s4x / 表示-01
		:ARG0 (s4p / person
			:name (s4n3 / name
				:op1 "阿耀"))
		:ARG1 (s4x22 / 给-01
			:ARG0 (s4a3 / and
				:op1 (s4x28 / 同学
					:place (s4u2 / university
						:name (s4n2 / name
							:op1 "城大")))
				:op2 (s4x27 / 朋友
					:place (s4u / university
						:name (s4n / name
							:op1 "中大"))))
			:ARG1 (s4a2 / and
				:op1 (s4x25 / 鼓励
					:mod (s4x26 / 莫大))
				:op2 (s4x24 / 支持))
			:ARG2 (s4x23 / 他
				:refer-number singular
				:refer-person 3rd))
		:topic (s4x2 / 原因
			:mod (s4x3 / 坚持)
			:ARG1-of (s4x4 / 提到-01
				:aspect performance))
		:aspect performance)
	:ARG2 (s4x5 / 感到-01
		:ARG0 (s4x6 / 中学老师
			:quant "一些")
		:ARG1 (s4a / and
			:op1 (s4x7 / 错愕)
			:op2 (s4x8 / 不解))
		:temporal (s4x9 / 听闻-01
			:ARG1 (s4x10 / 事
				:quant (s4x11 / 此
					:refer-number singular))
			:aspect performance)
		:aspect performance
		:topic-of (s4x12 / 表示-01
			:ARG0 (s4x13 / 阿耀)
			:ARG1 (s4q / quote
				:content (s4x14 / 好玩-01
					:ARG0 (s4x15 / 人生
						:ARG1-of (s4i2 / identity-91
							:ARG2 (s4x16 / 游戏
								:quant (s4x17 / 这)
								:unit (s4x18 / 场))))
					:aspect performance
					:condition (s4x19 / 大起大落)))
			:aspect performance)))

# document level annotation (this sentence's part):
(s4s0 / sentence
	:temporal ((document-creation-time :depends-on s4x14)
		(s3x16 :depends-on s4x4)
		(s4x4 :depends-on s4x)
		(s4x :before s4x22)
		(s4x22 :overlap s4x5)
		(s4x5 :after s4x12))
	:modal ((root :modal author)
		(author :full-affirmative s4x)
		(author :full-affirmative s4x5)
		(author :full-affirmative s4x4)
		(author :full-affirmative s4x9)
		(author :full-affirmative s4x14)
		(author :full-affirmative s4x12)
		(author :full-affirmative s4x14)))
```

### Sentence (chinese_umr-0012, sentence 5)

```
Words: 在 COVID-19 疫情 反复 震荡 下 ， 阿耀 于 2022 年 年底 染疫 ， 不得不 于 竹篙湾 检疫 中心 渡过 圣诞 ， 在 只有 连花清瘟 胶囊 的 情况 下 仍然 坚持 温书 ， 并 于 元旦 前 康复 。

# sentence level graph:
(s5a / and
	:op1 (s5c / consecutive
		:op1 (s5x / 染疫-00
			:ARG0 (s5i2 / individual-person
				:name (s5n / name
					:op1 "阿耀"))
			:year (s5x2 / 2022
				:part-of (s5x3 / 年底))
			:aspect performance)
		:op2 (s5x7 / 渡过-01
			:ARG1 (s5f / festival
				:name (s5n2 / name
					:op1 "圣诞"))
			:place (s5g / government-organization
				:name (s5n3 / name
					:op1 "竹篙湾"
					:op2 "检疫"
					:op3 "中心"))
			:aspect performance)
		:temporal (s5x4 / 震荡-01
			:ARG0 (s5x6 / 疫情
				:mod (s5c2 / covid-19))
			:mod (s5x5 / 反复)
			:aspect performance)
		:mod (s5x8 / 不得不))
	:op2 (s5a2 / and
		:op1 (s5h / have-condition-91
			:op1 (s5x9 / 温书-00
				:ARG1-of (s5x12 / 坚持-01
					:mod (s5x13 / 仍然)
					:aspect state)
				:aspect performance)
			:op2 (s5h2 / have-91
				:ARG2 (s5p / product
					:name (s5n5 / name
						:op1 "连花清瘟"
						:op2 "胶囊"))
				:mod (s5x14 / 只)))
		:op2 (s5x10 / 康复-01
			:temporal (s5x11 / 前
				:op1 (s5f2 / festival
					:name (s5n4 / name
						:op1 "元旦")))
			:aspect performance)))

# document level annotation (this sentence's part):
(s5s0 / sentence
	:temporal ((document-creation-time :overlap s5x2)
		(document-creation-time :overlap s5x)
		(s5x :after s5x3)
		(s5x3 :depends-on s5x6)
		(s5x3 :after s5x8))
	:modal ((root :modal author)
		(author :full-affirmative s5x)
		(author :full-affirmative s5x3)
		(author :full-affirmative s5x6)
		(author :full-affirmative s5x8)))
```

### Sentence (chinese_umr-0012, sentence 6)

```
Words: 同时 为了 缓解 压力 ， 作为 维基百科 编者 的 他 于 维基百科 的 工作 也 一点 没 落下 ， 成功 完成 了 他 在 美国 专题 的 目标 计划 。

# sentence level graph:
(s6a / and
	:op1 (s6x / 落下-01
		:ARG0 (s6x6 / 他
			:refer-person 3rd
			:refer-number singular
			:ARG0-of (s6x7 / 编者
				:mod (s6x8 / 维基百科)))
		:ARG1 (s6w2 / 工作
			:mod (s6w3 / 维基百科))
		:degree (s6x2 / 一点)
		:aspect performance)
	:op2 (s6x3 / 完成-01
		:ARG0 s6x6
		:ARG1 (s6g / 计划
			:mod (s6g2 / 目标)
			:topic (s6t / 专题
				:mod (s6c / country
					:name (s6n / name
						:op1 "美国"))))
		:manner (s6x4 / 成功)
		:aspect performance)
	:temporal (s6t2 / 同时)
	:purpose (s6x5 / 缓解-01
		:ARG1 (s6y / 压力)
		:aspect performance))

# document level annotation (this sentence's part):
(s6s0 / sentence
	:temporal ((s5x3 :depends-on s6t2)
		(s6t2 :depends-on s6x)
		(s6t2 :depends-on s6x3))
	:modal ((root :modal author)
		(author :full-negative s6x)
		(author :full-affirmative s6x3)
		(author :full-affirmative s6x5))
	:coref ((s1x6 :same-entity s6x6)))
```

### Sentence (chinese_umr-0012, sentence 7)

```
Words: 到了 四月 初 ， 阿耀 已经 完成 了 1980 年 至 2022 年 的 所有 数学 DSE 分卷 、 1984 至 2022 年 的 所有 化学 DSE 分卷 、 2012 至 2022 年 的 所有 英文 DSE 分卷 ， 还 做 了 大量 的 模拟 试题 。

# sentence level graph:
(s7a / and
	:ARG1 (s7x / 完成-01
		:ARG0 (s7p / person
			:name (s7n / name
				:op1 "阿耀"))
		:ARG1 (s7a2 / and
			:op1 (s7x2 / 分卷
				:ARG1 (s7d3 / date-interval)
				:mod (s7x3 / 数学)
				:mod (s7x4 / DSE)
				:mod (s7x9 / 至-01
					:ARG1 (s7x10 / 2022年)
					:ARG2 (s7x16 / 1980年)
					:quant (s7x17 / 所有)))
			:op2 (s7x5 / 分卷
				:mod (s7d / DSE)
				:mod (s7x6 / 化学)
				:mod (s7x18 / 至-01
					:ARG1 (s7x19 / 2022年)
					:ARG2 1984
					:quant (s7x20 / 所有)))
			:op3 (s7x7 / 分卷
				:mod (s7d2 / DSE)
				:mod (s7x8 / 英文)
				:mod (s7x21 / 至-01
					:ARG1 (s7x22 / 2022年)
					:ARG2 (s7x23 / 2012))))
		:aspect performance)
	:ARG2 (s7x12 / 做-01
		:ARG0 s7p
		:ARG1 (s7x13 / 试题
			:mod (s7x14 / 模拟)
			:quant (s7x15 / 大量)))
	:temporal (s7m / month
		:part (s7x11 / 初)
		:quant 4))

# document level annotation (this sentence's part):
(s7s0 / sentence
	:temporal ((s5x8 :after s7x)
		(s7x :overlap s7x12))
	:modal ((root :modal author)
		(author :full-affirmative s7x)
		(author :full-affirmative s7x12)))
```

### Sentence (chinese_umr-0012, sentence 8)

```
Words: 阿耀 向 维基 新闻 表示 ： “ 有时 压力 并 不 是 一件 坏事 ， 因为 只有 压力 才 会 推动 一个 人 去 发挥 他 所有 的 力 和 爆发 他 的 小宇宙 。”

# sentence level graph:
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

# document level annotation (this sentence's part):
(s8s0 / sentence
	:temporal ((s2x :depends-on s8x))
	:modal ((root :modal author)
		(author :full-affirmative s8x2)
		(author :full-affirmative s8p)
		(author :full-negative s8i3)
		(author :full-negative s8p)
		(s8p :full-affirmative s8x))
	:coref ((s8x4 :same-entity s8x10)))
```

