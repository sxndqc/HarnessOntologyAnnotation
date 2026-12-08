

### A passage with its document-level relations (navajo_umr-0001, sentences 1-5)

Input:

1	Ałk’idą́ą́’ díí nahasdzáán nihił dah si’ánígíí bikáa’gi ’ádahóót’įįd ha’níigo baa dahane’
2	Ch’óol’į́’í hoolyéegi ’áhóót’įįd daaní
3	’Áłtsé Hastiin dóó ’Áłtsé ’Asdzą́ą́ wolyéii ’índa Yoołgaii ’Asdzą́ą́ dóó ’Asdzą́ą́ Nádleehé ’ahíjiikaigo nidzíiztą́ jiní
4	Ńléídę́ę́’ hayííłką́ągo ’Áłtsé Hastiin ’azhdoolish biniiyé ch’ízhníyáago Ch’óol’į́’í si’ą́ąjį’ ’ajííghal ńt’éé’ bílátahgi t’áá ’áłtsíísígo k’os bił dah shoogish jiní
5	Yah ’anídzoodzáago Ńléí la’ ha’át’éego Ch’óol’į́’í bílátahgi k’os bił dah shoogish

Answer:

# ::snt 1
# sentence level graph:
(s1e / exist-91
    :ARG1 (s1d / dahane’
        :topic (s1h / ha’níigo
            :theme (s1x / ’ádahóót’įįd
                :place (s1b2 / bikáa’gi-
                    :part (s1n / nahasdzáán
                        :mod (s1d2 / díí)
                        :place-of (s1s / si’ánígíí
                            :mod (s1d3 / dah-)
                            :companion (s1p / person
                                :refer-person 1st
                                :refer-number plural)
                            :aspect state)))
                :time (s1a / ałk’idą́ą́’)
                :aspect performance
                :quote s1h))
        :refer-number plural)
    :aspect state)

# ::snt 2
# sentence level graph:
(s2d / daaní
    :actor (s2p / person
        :refer-person 3rd
        :refer-number plural)
    :theme (s2x / ’áhóót’įįd
        :place (s2m / mountain
            :name (s2n / name
                :op1 "Ch’óol’į́’í"))
        :aspect performance
        :quote s2d)
    :aspect habitual)

# ::snt 3
# sentence level graph:
(s3j / jiní
    :aspect habitual
    :theme (s3n / nidzíiztą́
        :actor (s3a / and
            :op1 (s3p / person
                :name (s3n2 / name
                    :op1 "Áłtsé"
                    :op2 "Hastiin"))
            :op2 (s3p2 / person
                :name (s3n3 / name
                    :op1 "’Áłtsé"
                    :op2 "’Asdzą́ą́"))
            :op3 (s3p3 / person
                :name (s3n4 / name
                    :op1 "Yoołgaii"
                    :op2 "’Asdzą́ą́"))
            :op4 (s3p4 / person
                :name (s3n5 / name
                    :op1 "Asdzą́ą́"
                    :op2 "Nádleehé")))
        :temporal (s3x / ’ahíjiikaigo
            :aspect performance
            :actor s3a
            :modal-strength full-affirmative)
        :aspect performance
        :quote s3j
        :modal-strength full-affirmative)
    :modal-strength full-affirmative)

# ::snt 4
# sentence level graph:
(s4j / jiní
    :aspect habitual
    :theme (s4x / ’ajííghal
        :aspect endeavor
        :quote s4j
        :experiencer (s4p / person
            :name (s4n / name
                :op1 "’Áłtsé"
                :op2 "Hastiin"))
        :stimulus (s4m / mountain
            :name (s4n2 / name
                :op1 "Ch’óol’į́’í")
            :part-of (s4b / bílátahgi
                :place-of (s4s2 / shoogish
                    :aspect state
                    :manner (s4d2 / dah)
                    :undergoer (s4k2 / k’os
                        :ARG1-of (s4h2 / have-mod-91
                            :ARG2 (s4x3 / ’áłtsíísígo
                                :mod (s4t2 / t’áá))
                            :aspect state)))))
        :temporal (s4c / ch’ízhníyáago
            :aspect performance
            :actor s4p
            :purpose (s4x2 / ’azhdoolish
                :aspect activity
                :actor s4n)
            :temporal (s4h / hayííłką́ągo
                :aspect performance
                :place (s4x4 / ńléídę́ę́’)))))

# ::snt 5
# sentence level graph:
(s5j / jiní
    :aspect habitual
    :modal-strength full-affirmative
    :theme (s5j2 / jiní
        :aspect activity
        :modal-strength full-affirmative
        :temporal (s5x / ’anídzoodzáago
            :aspect performance
            :modal-strength full-affirmative
            :actor (s5p / person
                :refer-person 3rd
                :refer-number singular))
        :actor s5p
        :theme (s5s / shoogish
            :aspect state
            :modal-strength full-affirmative
            :quote s5j2
            :reason (s5h / ha’át’éego-)
            :place (s5b / bílátahgi
                :part (s5m / mountain
                    :name (s5n / name
                        :op1 "Ch’óol’į́’í")))
            :undergoer (s5k / k’os)
            :manner (s5d / dah)
            :mode interrogative)))

# document level relations:
(d / document
    :temporal ((document-creation-time :before s1e)
        (s1e :contained s1d)
        (s1d :before s1x)
        (s1x :depends-on s1a)
        (document-creation-time :overlap s2d)
        (s2d :before s2x)
        (s3j :before s2n)
        (document-creation-time :before s3j)
        (s2n :before s2x)
        (s4j :before s4x)
        (s4x :contained s4s2)
        (s4x2 :before s4h)
        (s4c :after s4x2)
        (s5j :before s5x)
        (s5s :contained s5x))
    :modal ((root :modal author)
        (author :full-affirmative s1s)
        (author :full-affirmative s1h)
        (author :full-affirmative s1e)
        (author :full-affirmative s2x)
        (author :full-affirmative s2d)
        (s4p :full-affirmative s4x)
        (author :full-affirmative s4s2)
        (author :full-affirmative s4p)
        (author :full-affirmative s4x2)
        (author :full-affirmative s4h)
        (author :full-affirmative s4c)
        (author :full-affirmative s4j))
    :coref ((s1h :same-event s2d)
        (s1x :same-event s2x)
        (s5s :same-event s4s2)))
