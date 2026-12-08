- This document is a Chinese Wikipedia article about a Detective Conan / Kindaichi DS game. It has about 82 sentences: plot summary, game mechanics, then release and sales. Earlier lessons still hold:
  - Ordinary nouns are bare Chinese words.
  - Verbs and event nouns take a sense number, usually `-01`. Use `-00` when there is no clear sense, e.g. 神隐-00, 失忆-00, 通信-00.
  - Some words take another sense: 让-02, 需要-02, 作为-02, 抢-04, 进行-04, 发展-05, 结合-02, 下降-02, 通过-02.
  - Keep the graph well-formed.

- Names:
  - Write every word of a name as its own `:opN`. A title in 《》 is a `game` or other type whose name includes the brackets and every token.
  - Where tokenization splits the name, keep it, e.g. "日暮" "岛".
  - Type notes:
    - Persons are `individual-person`. Islands are `island`.
    - Companies are `company`. Magazines are `magazine`.
    - A platform such as 任天堂 DS or NDS is `product` and goes under `:medium` of the game.
    - Countries are `country`.
  - Coreference to a name node is made through the entity node, never the `name` node.

- Appositives, occupations and equations:
  - "X 是 Y" and appositive "X, Y" are `identity-91`, with `:ARG1-of (identity-91 :ARG2 ...)` when it is a modifier.
  - Roles such as 真凶, 者 and 领袖 are also `identity-91 :ARG2`.
  - Kin and role relations (女儿, 同学, 母亲, 秘书, 导师) use `have-rel-role-92`; the gold writes the old `-91` with `:ARG3` for the role. I follow the spec's `-92`.
  - 掌权者 is `者 :ARG0-of 掌权-01`, aspect state.
  - Definitions such as "A 游戏 即 B" ("X game means doing Y") are `identity-91` with the definiens as `:ARG2`.

- Reported claims:
  - 声称 takes a clause as `:ARG1`. The claimed content is often an `identity-91`.
  - Do not use `:quote` here.
  - 宣布 and 表示 are performance events with `:ARG1`.
  - The guidelines say that for the complement of attitude verbs, the experiencer is the conceiver and the value depends on the verb:
    - Factive verbs give full-affirmative.
    - Intention and obligation (需要, 决定) give partial-affirmative.
    - Permission and desire (让, want) give neutral-affirmative.
  - The gold is inconsistent: it uses `unspecified` for the complement of 让, 需要 and 决定. I would use the guideline values, but accept that `unspecified` is possible.

- Aspect:
  - Narrated plot events are `performance`.
  - 找出 and 发现 are `performance`.
  - Copulas, 包含, 让, 需要, 知道 and 掌权 are `state`.
  - Nominal events used as modifiers or purposes, such as 通信, 对话, 解决 and 侦查, are `process`.
  - Add `:aspect` to every event.

- Time:
  - "X 后", "X 前", "X 内", "期间" and "截至" are a concept (后, 前, 内) with `:op1` the event or date, placed under `:temporal`.
  - "25年前" is `前 :op1 (temporal-quantity :quant 25 :unit 年)`.
  - Adverbs 最终, 随即, 之后, 当晚 and 最后 are bare `:temporal` concepts.
  - Dates are `date-entity` with `:year :month :day`.
  - Dates and sales counts are plain numbers in `:quant`. Write 73,929 as 73929, and use `:unit 套`.
  - "第六高" is `have-degree-91` with `:ARG2 高` and `:ARG3 (ordinal-entity :value 6)`.

- Discourse:
  - 但是, 可是 and 但 are `but-91`. The first clause is `:ARG1`; the contrasted clause is `:ARG2`. If there is only one clause, put it under `:ARG1`.
  - 并, 而, and 且 are `and`. 之后 and sequences are `consecutive`.
  - Causes (因此, 因, 以) are `have-reason-91`, or `:reason` and `:purpose` slots.
  - Conditions (若) are `have-condition-91`.
  - Lists of "分别是 A、B、C" are `and` under `identity-91 :ARG2` with `:mod 分别`.
  - 其中包括 is `include-91` or `包括-01 :ARG1 (and ...)`.
  - A group with a leader plus 等 is `人 :ARG2-of include-91 :ARG1 (and name 等)`.
  - The gold keeps particles such as 均, 都, 还, 亦, 更, 却 and 便 as `:mod` or `:quant`. I keep them as `:mod`.

- Locations and existence:
  - "有 N 个 X" in a presentational sense is `exist-91`.
  - A location predicate is `have-location-91` or `have-place-91`, with `:ARG1` the theme and `:ARG2` the place.
  - 在 X 上 or X 下 is `上 :op1 X` or `下 :op1 X` under `:place`.

- Pronouns and ellipsis:
  - An unresolved 他们 is `(person :refer-person 3rd :refer-number plural)`. Reuse it by variable across clauses of the same sentence.
  - A dropped argument is re-used by variable.
  - The gold uses `implicit-argument` and `implicit-predicate`, which are noise. I avoid them.

- Document level:
  - Temporal: `(document-creation-time :before first-event)` for narrated plot events, then `:after`, `:before` or `:overlap` among events.
  - Game-mechanics and description sentences use `(document-creation-time :overlap event)`.
  - Modal: `(root :modal author)` once at the start, then `(author :full-affirmative e)` for each event.
  - Complements of 让 and 需要 hang under the agent or the modal event.
  - Coref: `:same-entity` chains for characters (柯南, 金田一, 日冲龙平) and islands (夕闇岛, 日暮岛). `:same-event` links repeated events such as 惨剧 and 调查. The game 此游戏 is a `:same-entity` chain.
  - The gold's modal and coref lists are noisy, with duplicates and wrong ids. Keep mine clean.
