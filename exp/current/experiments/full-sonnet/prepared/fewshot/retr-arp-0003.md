### Example 1 (arapaho_umr-0002, sentence 40)

Sentence: wohei nuhu' heecisneyei3o'ohoeneit , ne'nii'ho'wohoe'et nehe' tei'ox .

(s40h / ho'wohoe-00
    :actor (s40p / person
        :name (s40n / name :op1 "tei'ox"
                :ARG1-of (s40m / mean-91
                    :ARG2 (s40t2 / tei'oxuho')))
        :mod (s40n2 / nehe'))
    :undergoer (s40t / thing
        :part-of s40p)
    :temporal (s40n3 / neyei3o'ohoen-00
        :actor (s40p2 / person
            :refer-person 3rd
            :refer-number singular
            :mod (s40n4 / nuhu'))
        :undergoer s40t
        :aspect activity)
    :aspect performance)

Document-level relations among its own nodes: (s40h :contains s40n3) (author :full-affirmative s40h) (author :partial-affirmative s40n3)

### Example 2 (arapaho_umr-0002, sentence 38)

Sentence: ne'iiP hoowP heniixoohok nehe' nihii tei'oxuho' .

(s38h / hiix-00
    :experiencer (s38p / person
        :refer-person 3rd
        :refer-number singular)
    :stimulus (s38p2 / person
        :name (s38n2 / name :op1 "tei'oxuho'"
                :ARG1-of (s38m / mean-91
                    :ARG2 (s38t / tei'oxuho')))
        :mod (s38n / nehe'))
    :polarity -
    :aspect performance)

Document-level relations among its own nodes: (author :full-negative s38h)

### Example 3 (arapaho_umr-0002, sentence 30)

Sentence: 'oh xonou he'ihnoohobe' hi'in bee'e'eini3 ;

(s30n / noohob-00
    :experiencer (s30p / person
        :theme-of (s30b / be'e'ei-00
            :aspect state)
        :mod (s30h / hi'in))
    :stimulus (s30p2 / person
        :refer-person 3rd
        :refer-number singular)
    :temporal (s30x / xonou)
    :aspect performance)

Document-level relations among its own nodes: (s30x :contains s30n) (s30n :contains s30b) (author :full-affirmative s30n) (author :full-affirmative s30b)

### Example 4 (arapaho_umr-0002, sentence 53)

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

### Example 5 (arapaho_umr-0002, sentence 41)

Sentence: heihii he'ihco'oekuu nehe' nih'oo3oo .

(s41c / co'oekuu-00
    :theme (s41n / nih'oo3oo
        :mod (s41n2 / nehe'))
    :temporal (s41h / heihii)
    :aspect state)

Document-level relations among its own nodes: (s41h :overlap s41c) (author :full-affirmative s41c)

### Example 6 (arapaho_umr-0002, sentence 14)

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

### Example 7 (arapaho_umr-0002, sentence 20)

Sentence: " hinit bee'e'eit nih'oo3oo " ;

(s20e / event
    :actor (s20p / person)
    :theme (s20e2 / exist-91
        :ARG1 (s20h / hinit)
        :ARG2 (s20n / nih'oo3oo
            :theme-of (s20b / be'e'ei-00
                :aspect state)
            :aspect state)
        :aspect state
        :quote s20e)
    :recipient (s20p2 / person)
    :aspect performance)

Document-level relations among its own nodes: (s20e2 :contains s20e) (s20e2 :contains s20b) (author :full-affirmative s20e) (author :full-affirmative s20p) (s20p :full-affirmative s20e2) (s20p :full-affirmative s20b)

### Example 8 (arapaho_umr-0002, sentence 36)

Sentence: " hee , nohci'heetneniniixoo3e3en , " hee3oohok .

(s36h / hee3-00
    :actor (s36p / person
        :refer-person 3rd
        :refer-number singular)
    :theme (s36a / and
        :op1 (s36h2 / hee)
        :op2 (s36n / neniniixoo3-00
            :actor s36p
            :undergoer s36p2
            :aspect performance)
        :quote s36h)
    :recipient (s36p2 / person
        :refer-person 3rd
        :refer-number singular)
    :aspect performance)

Document-level relations among its own nodes: (s36h :after s36n) (author :full-affirmative s36h) (author :full-affirmative s36p) (s36p :full-affirmative s36n)

### Example 9 (arapaho_umr-0002, sentence 50)

Sentence: biibiiwoohu nehe' nih'oo3oo .

(s50b / biibiiwoohu-00
    :actor (s50n / nih'oo3oo
        :mod (s50n2 / nehe'))
    :aspect activity)

Document-level relations among its own nodes: (author :full-affirmative s50b)

### Example 10 (arapaho_umr-0002, sentence 9)

Sentence: " wohei heihtoustoobe ?

(s9e / event
    :actor (s9p2 / person)
    :theme (s9t / toustoo-00
        :mode interrogative
        :actor (s9p / person
            :refer-person 2nd
            :refer-number plural)
        :theme (s9u / umr-unknown)
        :aspect performance
        :quote s9e)
    :recipient s9p
    :aspect performance)

Document-level relations among its own nodes: (author :full-affirmative s9e) (author :full-affirmative s9p2) (s9p2 :full-affirmative s9t)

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
