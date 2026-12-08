### Example 1 (arapaho_umr-0002, sentence 53)

Sentence: hohkonee sehno'uukohe' nehe' tei'ox , siine'3o'ohoeneit .

(s53c / consecutive
    :op1 (s53n3 / no'uukoh-00
        :actor (s53p / person
        :name (s53n / name :op1 "tei'ox"
            :ARG1-of (s53m / mean-91
                :ARG2 (s53t / tei'oxuho')))
            :mod (s53n2 / nehe'))
        :goal (s53p3 / place)
        :start (s53p4 / place)
        :aspect performance)
    :op2 (s53x / 3o'ohoen-00
        :actor s53p
        :undergoer (s53p2 / person
            :refer-person 3rd
            :refer-number singular)
        :degree intensifier
        :aspect performance)
    :mod (s53h / hohkonee))

Document-level relations among its own nodes: (author :full-affirmative s53n3) (author :full-affirmative s53x)

### Example 2 (arapaho_umr-0002, sentence 41)

Sentence: heihii he'ihco'oekuu nehe' nih'oo3oo .

(s41c / co'oekuu-00
    :theme (s41n / nih'oo3oo
        :mod (s41n2 / nehe'))
    :temporal (s41h / heihii)
    :aspect state)

Document-level relations among its own nodes: (s41h :overlap s41c) (author :full-affirmative s41c)

### Example 3 (arapaho_umr-0002, sentence 51)

Sentence: noh ne'nih'iisiini ho3tonoot nuhu' nii3oo3o'ohoenee hiniito'eino , hei'neniniixouht nuhu' nehe' nih'oo3oo .

(s51h / ho3ton-00
    :actor (s51p / person
        :refer-person 3rd
        :refer-number singular)
    :affectee (s51n / nih'oo3oo
        :mod (s51n2 / nehe')
        :actor-of (s51x / 3oo3o'ohoen-00
            :undergoer (s51p2 / person
                :refer-person 3rd
                :refer-number plural
                :ARG1-of (s51h2 / have-rel-role-92
                    :ARG2 s51p
                    :ARG3 (s51h3 / hiniito'ei)))
            :aspect habitual))
    :manner (s51n3 / neniniixouhu-00
        :actor s51p
        :undergoer s51n
        :aspect performance)
    :aspect performance)

Document-level relations among its own nodes: (author :full-affirmative s51h) (author :full-affirmative s51x) (author :full-affirmative s51n3)

### Example 4 (arapaho_umr-0002, sentence 54)

Sentence: noh nee'eesise' nuhu' hoo3itoo .

(s54n / nee'eesise-00
    :theme (s54h / hoo3itoo
        :mod (s54n2 / nuhu'))
    :aspect state)

Document-level relations among its own nodes: (author :full-affirmative s54n)

### Example 5 (arapaho_umr-0002, sentence 14)

Sentence: " noh nee3ebciiteini3i xonou niiyihoonoot . "

(s14e / event
    :actor (s14p3 / person)
    :theme (s14y / yihoon-00
        :actor (s14p / person
            :refer-person 3rd
            :refer-number singular)
        :goal (s14p2 / person
            :refer-person 3rd
            :refer-number plural)
        :temporal (s14n2 / nee3ebciitei-00
            :actor s14p2
            :aspect habitual)
        :temporal (s14x / xonou)
        :aspect habitual
        :quote s14e)
    :recipient (s14p4 / person)
    :aspect performance)

Document-level relations among its own nodes: (s14n2 :after s14x) (s14y :contains s14x) (author :full-affirmative s14e) (author :full-affirmative s14p3) (s14p3 :full-affirmative s14y) (s14p3 :full-affirmative s14n2)

### Example 6 (arapaho_umr-0002, sentence 50)

Sentence: biibiiwoohu nehe' nih'oo3oo .

(s50b / biibiiwoohu-00
    :actor (s50n / nih'oo3oo
        :mod (s50n2 / nehe'))
    :aspect activity)

Document-level relations among its own nodes: (author :full-affirmative s50b)

### A passage with its document-level relations (arapaho_umr-0002, sentences 1-5)

Input:

1	hinee hooxono'o , hinit 3ebiihi' , noobe'einiihi' , hooxono'o he'ih3ebii[3ii]kohe' .
2	3eboowuniihiikohe' .
3	he'ih'iiwoniistoo3i hinee sosoni' .
4	he'ih'e3ebiikohe' .
5	yiisiikohe' .

Answer:

# ::snt 1
# sentence level graph:
(s1x / 3ebiikoh-00
    :actor (s1p / person
        :refer-person 3rd
        :refer-number singular)
    :direction (s1h3 / human-settlement
        :name (s1n / name :op1 "hooxono'o")
        :mod (s1h / hinee)
        :mod (s1h2 / hinit)
        :mod (s1x2 / 3ebiihi'))
    :direction (s1n2 / noobe'einiihi')
    :aspect activity)

# ::snt 2
# sentence level graph:
(s2x / 3eboowuniihiikoh-00
    :actor (s2p / person
        :refer-person 3rd
        :refer-number singular)
    :direction (s2d / direction)
    :goal (s2p2 / place)
    :aspect activity)

# ::snt 3
# sentence level graph:
(s3h3 / have-goal-91
    :ARG1 s3p
    :ARG2 (s3h2 / human-settlement
        :name (s3n2 / name :op1 "sosoni'")
        :mod (s3h4 / hinee))
    :purpose (s3n / niistoo-00
        :actor (s3p / person
            :refer-person 3rd
            :refer-number singular)
        :aspect activity)
    :aspect activity)

# ::snt 4
# sentence level graph:
(s4h / he3ebiikoh-00
    :actor (s4p / person
        :refer-person 3rd
        :refer-number singular)
    :goal (s4p2 / place)
    :aspect performance)

# ::snt 5
# sentence level graph:
(s5y / yiisiikoh-00
    :actor (s5a / animal
        :refer-person 3rd
        :refer-number singular)
    :theme (s5p / person
        :refer-person 3rd
        :refer-number singular)
    :direction (s5p2 / place)
    :start (s5p3 / place)
    :aspect activity)

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1x)
        (document-creation-time :before s2x)
        (document-creation-time :before s3n)
        (s3h3 :after s3n)
        (s3h3 :overlap s4h))
    :modal ((author :full-affirmative s1x)
        (author :full-affirmative s2x)
        (author :full-affirmative s3h3)
        (author :partial-affirmative s3n)
        (author :full-affirmative s4h)
        (author :full-affirmative s5y))
    :coref ((s1h3 :same-entity s2p2)
        (s1n2 :same-entity s2d)
        (s1x :same-event s2x)
        (s2p :same-entity s3p)
        (s1x :same-event s3h3)
        (s3p :same-entity s4p)
        (s4h :same-event s5y)
        (s4p :same-entity s5p)
        (s4p2 :same-entity s5p2)))
