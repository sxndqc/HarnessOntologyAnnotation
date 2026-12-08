### Example 1 (arapaho_umr-0002, sentence 13)

Sentence: " niineniniixouht xonou nonoohowoo3i 3owo3neniteeno ; .

(s13e / event
    :actor (s13p2 / person)
    :theme (s13n / neniniixouhu-00
        :actor (s13p / person
            :refer-person 3rd
            :refer-number singular)
        :companion s13x2
        :temporal (s13x / xonou)
        :temporal (s13n2 / nonoohow-00
            :experiencer s13p
            :stimulus (s13x2 / 3owo3nenitee
                :refer-number plural)
            :aspect performance)
        :aspect habitual
        :quote s13e)
    :recipient (s13p3 / person)
    :aspect performance)

Document-level relations among its own nodes: (s13n :before s13n2) (s13n2 :contained s13x) (author :full-affirmative s13e) (author :full-affirmative s13p2) (s13p2 :full-affirmative s13n) (s13p2 :full-affirmative s13n2)

### Example 2 (arapaho_umr-0002, sentence 48)

Sentence: hoowP hoowP hoowP honoot , hei'tesni'ee3o'[ow]ohoenoot nuhu' .

(s48h / have-duration-91
    :ARG1 (s48e / event
        :polarity -
        :aspect state)
    :ARG2 (s48h2 / honoot
        :op1 (s48x / 3o'ohoen-00
            :actor (s48p / person
                :refer-person 3rd
                :refer-number singular)
            :undergoer (s48t / thing
                :part-of (s48p2 / person
                    :refer-person 3rd
                    :refer-number singular)
                :mod (s48n / nuhu'))
            :degree intensifier
            :aspect performance)))

Document-level relations among its own nodes: (s48x :after s48e) (author :full-affirmative s48h2) (author :full-negative s48e)

### Example 3 (arapaho_umr-0002, sentence 52)

Sentence: he'ih'iiP heenoo heeyowciiteini3i 3owo3neniteeno he'ih'iiyihoonee , he'ih'ii3oo3o'ohoenee .

(s52c / consecutive
    :op1 (s52y / yihoon-00
        :actor (s52p / person
            :refer-person 3rd
            :refer-number singular)
        :goal s52x2
        :aspect habitual)
    :op2 (s52x / 3oo3o'ohoen-00
        :actor s52p
        :undergoer s52x2
        :aspect habitual)
    :frequency (s52r / rate-entity-91
        :ARG4 (s52c2 / ciitei-00
            :actor (s52x2 / 3owo3nenitee
                :refer-number plural)
            :goal (s52p2 / place)
            :aspect performance)))

Document-level relations among its own nodes: (past-reference :contains s52c2) (s52c :after s52y) (s52y :after s52x) (author :full-affirmative s52c2) (author :full-affirmative s52y) (author :full-affirmative s52x)

### Example 4 (arapaho_umr-0002, sentence 19)

Sentence: " yeh , heihtoustoobe ? "

(s19e / event
    :actor (s19p2 / person)
    :theme (s19t / toustoo-00
        :mode interrogative
        :actor (s19p / person
            :refer-person 2nd
            :refer-number plural)
        :theme (s19u / umr-unknown)
        :mod (s19y / yeh)
        :aspect performance
        :quote s19e)
    :recipient s19p
    :aspect performance)

Document-level relations among its own nodes: (s19e :before s19t) (author :full-affirmative s19e) (author :full-affirmative s19p2) (s19p2 :full-affirmative s19t)

### Example 5 (arapaho_umr-0002, sentence 25)

Sentence: " hee , hohkonee heenehno'uukoheinoo . "

(s25e / event
    :actor s25p
    :theme (s25h2 / hehno'uukohei-00
        :actor (s25p / person
            :refer-person 1st
            :refer-number singular)
        :start (s25p3 / place)
        :goal (s25p2 / place)
        :temporal (s25h3 / hohkonee)
        :mod (s25h4 / hee)
        :aspect performance)
    :aspect performance)

Document-level relations among its own nodes: (s25e :depends-on s25h3) (s25e :after s25h2) (author :full-affirmative s25e) (author :full-affirmative s25p) (s25p :full-affirmative s25h2)

### Example 6 (arapaho_umr-0002, sentence 40)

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

### Example 7 (arapaho_umr-0002, sentence 51)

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

### Example 8 (arapaho_umr-0002, sentence 28)

Sentence: ceee3i' niitoukutooxowootiini' , he'ihtouku3ee hitoniho' ;

(s28t / touku3-00
    :actor (s28p / person
        :refer-person 3rd
        :refer-number singular)
    :theme (s28h / hitoniho'
        :possessor s28p)
    :place (s28p2 / place
        :place (s28c / ceee3i'
            :op1 (s28p3 / place))
        :place-of (s28t2 / toukutooxebei-00
            :aspect habitual))
    :aspect performance)

Document-level relations among its own nodes: (s28t :contains s28t2) (author :full-affirmative s28t) (author :full-affirmative s28t)

### Example 9 (arapaho_umr-0002, sentence 39)

Sentence: hee hoowP he'ih'iicooniini he'ih'iicoon3o'enowun hiicet .

(s39x / 3o'en-00
    :actor (s39p / person
        :refer-person 3rd
        :refer-number singular)
    :undergoer (s39h3 / hiicet
        :part-of (s39p2 / person
            :refer-person 3rd
            :refer-number singular))
    :mod (s39h2 / hee)
    :polarity -
    :aspect activity)

Document-level relations among its own nodes: (author :neutral-negative s39x)

### Example 10 (arapaho_umr-0002, sentence 20)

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
