## Errors

- **Named-person type.** In the programme text (海蒂·克隆, 提姆·冈恩, 苏珊·莎朗顿, Layana, Stanley, 海迪) and in the earthquake news (傅崐萁, 徐榛蔚, 张启楷, 王如意), the gold uses `individual-person`. Both runs wrote `person` because the notes say "news uses person". Only the 梵蒂冈 document used `person`.
- **Disaster and stoppage verbs.** For 罹难, 受伤, 失联, 倒塌, 半倒, 停驶 and 留置, the gold puts the affected entity in ARG1. Both runs used ARG0, which is what PropBank gives, but the gold is consistent on ARG1.
- **Nested place names.** The gold writes 台湾花莲县 and 花莲县秀林乡和平村 as one `county` node, with every word as a name op. Both runs nested `:place` chains instead. 全台 is `(region :name "全" "台")`, and 近海 is `:part-of` the county.
- **Wrong senses or bare nouns where the gold has an event.**
  - 穿着 is `穿-01`; run 1 wrote 穿着-01.
  - 晋身 and 投选 are `-00`; run 1 wrote -01.
  - 竞赛节目 is `(节目 :mod (竞赛-01))`; both runs wrote a bare noun.
  - 以投票方式 is `:manner (投票-01)`.
  - 心爱 is `心爱-01`; run 1 wrote a bare `:mod`.
- **Sentence 1 of the programme.** The gold root is `identity-91`, and 首播 hangs as `:ARG0-of` on the show, with `:place country` for 由美国. Both runs built an `and` root with the country as ARG0.
- **并会 and 优胜的两位设计师.** Run 1 created a `并会` node; the gold has `:mod (并)`. Both runs wrote `设计师 :mod 优胜` where the gold has `(优胜者 :quant 2 :unit 位)`.
- **起 and 内.**
  - 由X起 got `:temporal` in both runs; the gold and the notes use `:range`.
  - 在四个月内 is `:range (内 :op1 temporal-quantity)`; both runs wrote `:duration`.
- **Part nouns.** 杂志内页, 杂志封面 and 美国版的封面 take `:part` / `:part-of`. The runs used `:mod`, `:place` or `:topic`.
- **Enumerations after a colon.** 时尚之都：伦敦、巴黎… is `include-91` in the gold; both runs wrote `identity-91`.
- **Sentence-initial 但 and 鉴于 in the programme recap.** Both runs made `but-91` for the sentence-initial 但 in s32; the gold has no node. 鉴于X is `:ARG1-of (have-reason-91 :ARG2 X)`. In s24, the 但 clause stays inside the content of 被告知 (ARG1 is an `and`); the runs built `but-91` / `contrast-91`.
- **Recorded cases missed by both runs.**
  - 指导顾问 is `顾问 :ARG0-of 指导-02`.
  - 取代X在Y的位置 puts 位置 in ARG2.
  - A bare 第十一季 is `implicit-argument :ord`.
- **须 at document level.** The gold writes `(SUBJECT :full-affirmative 须-01)` and `(须-01 :unspecified EVENT)` for each event under it. Run 1 omitted the `:unspecified` triples altogether.
- **Titles and spouse in the news.**
  - 立法委员 is split into `委员 :mod 立法`; run 1 kept 立法委员 as one node.
  - 妻子 is `have-rel-role-91` in the gold.
  - 多家 is one `:quant` node, not `多` plus a 家 unit.
- **Counted designs.** 包含N款设计 uses the noun 设计; run 2 wrote 设计-01.

## Edits

```json
[
{"op":"modify","old":"- A named person is `person` or `individual-person` with `:name`. Biographies use `individual-person`. News documents (the 梵蒂冈 / 方济各 news) use `person`: both runs wrote individual-person there and lost every match. Never put `:refer-person`/`:refer-number` on a named person.","new":"- A named person is `individual-person` with `:name` by default: biographies, programme descriptions (海蒂·克隆, 提姆·冈恩) and the earthquake news (傅崐萁, 张启楷) all used it. ONLY the 梵蒂冈 / 方济各 news used `person`. Never put `:refer-person`/`:refer-number` on a named person.","why":"Gold used individual-person in docs 2 and 3; runs wrote person after the news rule"},
{"op":"add","new":"- Disaster and stoppage verbs take the affected entity as ARG1, not ARG0, even though the lookup says ARG0: `(罹难-01 :ARG1 (人 :quant 17))`. The same goes for 受伤-01, 失联-01, 留置-01, 倒塌-01, 半倒-01, 停驶-01 and 封闭-01.","why":"Gold consistently used ARG1 here; both runs used ARG0"},
{"op":"add","new":"- A chain of place names written together is ONE named node of the largest unit, with all words as ops: 台湾花莲县 → `(county :name (name :op1 \"台湾\" :op2 \"花莲\" :op3 \"县\"))`; 花莲县秀林乡和平村 → one county named 花莲 县 秀林 乡 和平 村. 全台 → `(region :name (name :op1 \"全\" :op2 \"台\"))`. 花莲县近海 → `(近海 :part-of county)`.","why":"Runs nested :place chains of separate entities"},
{"op":"add","new":"- More senses: 穿 / 穿着 → 穿-01; 晋身-00; 投选-00; 竞赛节目 → `(节目 :mod (竞赛-01 :aspect performance))`; 以投票方式 → `:manner (投票-01 :ARG0 voter)`; 心爱设计 → `(设计-01 :ARG1-of (心爱-01 :ARG0 …))`; 指导顾问 → `(顾问 :ARG0-of (指导-02 :ARG1 设计师))`. 取代X在Y的位置 → `(取代-01 :ARG1 X :ARG2 (位置 :ARG1-of (identity-91 :ARG2 Y)))`.","why":"Runs used 穿着-01, 晋身-01, bare 竞赛/投票/心爱 and :place 位置"},
{"op":"add","new":"- X是…节目，在DATE由COUNTRY首播 → the root is identity-91, with the show carrying `:ARG0-of (首播-01 :place (country …) :temporal (date-entity …))`. 由 + country + broadcast verb → `:place`, not ARG0.","why":"Both runs built an and root with the country as ARG0 of 首播"},
{"op":"add","new":"- 并会 / 并 → `:mod (并)`, never a 并会 node. 优胜的N位设计师 → `(优胜者 :quant N :unit (位))`, not `设计师 :mod 优胜`.","why":"Run 1 wrote a 并会 node; both runs wrote 设计师 :mod 优胜"},
{"op":"modify","old":"  - 由X起 → `:range (起 :op1 X)`.","new":"  - 由X起 → `:range (起 :op1 X)`, never `:temporal`. 在四个月内 → `:range (内 :op1 (temporal-quantity :quant 4 :unit (月)))`, not `:duration`.","why":"Both runs wrote :temporal 起 and :duration for 内"},
{"op":"add","new":"- A part named after its whole takes `:part`: 杂志内页 → `(内页 :part (杂志))`, 杂志封面 → `(封面 :part (杂志))`, 美丽佳人美国版的封面 → `(封面 :part (magazine …))`. X的时尚之都：A、B、C → `(时尚之都 :place X :ARG1-of (include-91 :ARG2 (and A B C)))`, not identity-91.","why":"Runs used :mod/:place/:topic and identity-91 here"},
{"op":"add","new":"- In a programme recap, a sentence-initial 但 / 而 linking to the previous sentence gets NO node (no but-91). 鉴于X(的关系) → `:ARG1-of (have-reason-91 :ARG2 X)` on the main event. In 被告知 A，但鉴于…B, both A and B are the told content: `(告知-01 :ARG1 (and :op1 A :op2 B …) :ARG2 person)`.","why":"Runs built but-91/contrast-91 roots in s24 and s32; gold has none"},
{"op":"add","new":"- A bare season reference (第十一季 without the show name) → `(implicit-argument :ord (ordinal-entity :value 11 :unit (季)))`, re-used: 所有第十一季的设计师 → `(设计师 :quant (所有) :part <that node>)`.","why":"Runs wrote a 第十一季 concept"},
{"op":"modify","old":"- 须 / 必须 in a \"rules of the challenge\" text is its own predicate: `(须-01 :ARG0 subject :ARG1 event)` with `:aspect state`, and the subject is re-used inside the event. Document level: `(author :full-affirmative 须-01)` and `(须-01 :unspecified EVENT)`.","new":"- 须 / 必须 in a \"rules of the challenge\" text is its own predicate: `(须-01 :ARG0 subject :ARG1 event)` with `:aspect state`, and the subject is re-used inside the event. Document level: `(SUBJECT :full-affirmative 须-01)` (the gold uses the subject variable as conceiver), plus `(须-01 :unspecified EVENT)` for EVERY event under 须, including purpose events.","why":"Gold used the subject as conceiver; run 1 omitted all :unspecified triples"},
{"op":"add","new":"- Titles in the news: 花莲县立法委员 → `(委员 :mod (立法) :place (county …))`, never one 立法委员 node. A wife: `(person … :ARG1-of (have-rel-role-91 :ARG2 husband :ARG4 (妻子)))`. 多家客运业者 → `(业者 :quant (多家))`: 多 + classifier is one :quant node with no :unit.","why":"Runs kept 立法委员 whole, nested 妻子 and split 多/家"},
{"op":"modify","old":"- 设计 meaning a designer's work (优胜设计, 其设计, 心爱设计) → `(设计-01 :ARG0 designer :mod (优胜))`, not the noun 设计 with :possessor.","new":"- 设计 meaning a designer's work (优胜设计, 其设计, 心爱设计) → `(设计-01 :ARG0 designer :mod (优胜))`, not the noun 设计 with :possessor. But counted designs inside a collection (包含6款设计的系列) are the noun: `(设计 :quant 6 :unit (款))`.","why":"Run 2 wrote 设计-01 inside 包含; gold used the noun"}
]
```