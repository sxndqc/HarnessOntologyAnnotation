### Example 1 (wsj0013.cz-A-all, sentence 18)

Sentence: Akcie společnosti PS of New Hampshire včera v kompozitním obchodování na Newyorské burze cenných papírů zaznamenaly pokles o 25 centů a skončily na 3.75 dolaru .

(s18a1 / and
        :op1 (s18z1 / zaznamenat-001
                      :aspect performance
                      :modal-strength full-affirmative
                      :ARG0 (s18a2 / akcie
                                     :refer-number plural
                                     :possessor (s18s1 / společnost
                                                         :refer-number singular
                                                         :name (s18n1 / name :op1 "PS" :op2 "of" :op3 "New" :op4 "Hampshire")))
                      :temporal (s18v1 / včera)
                      :place (s18o1 / obchodovat-001
                                      :aspect activity
                                      :modal-strength full-affirmative
                                      :ARG0 (s18e2 / entity)
                                      :ARG1 s18a2
                                      :ARG2 (s18e1 / entity))
                                      :manner (s18k1 / kompozitně)
                      :place (s18b1 / burza
                                      :refer-number singular
                                      :place (s18n2 / human-settlement
                                                      :refer-number singular
                                                      :name (s18n3 / name :op1 "New" :op2 "York"))
                                      :mod (s18p1 / papír
                                                    :refer-number plural
                                                    :mod (s18c1 / cenný)))
                      :ARG1 (s18p2 / poklesnout-001
                                     :aspect performance
                                     :modal-strength full-affirmative
                                     :extent (s18c2 / monetary-quantity
                                                      :quant 25
                                                      :unit (s18c3 / cent))
                                     :ARG1 s18a2))
        :op2 (s18s2 / skončit-004
                      :aspect performance
                      :modal-strength full-affirmative
                      :ARG1 s18a2
                      :ARG2 (s18d1 / monetary-quantity
                                      :unit (s18d2 / dolar)
                                      :quant 3.75)))

### Example 2 (pdtsc_146_2.05-B-s1-s25, sentence 21)

Sentence: Tenkrát se dělalo i v sobotu , tak možná i do soboty .

(s21s1 / say-91
    :aspect activity
        :modal-strength full-affirmative
        :ARG0 (s21p1 / person
            :refer-number singular
        :refer-person 1st)
    :ARG2 (s21p2 / person
        :refer-number singular
        :refer-person 2nd)
    :ARG1 (s21h1 / have-duration-91
        :aspect state
        :modal-strength neutral-affirmative
        :quote s21s1
        :clausal-marker (s21t2 / tak)
                :clausal-marker (s21m1 / možná)
            :reason (s21d1 / dělat-019
                :aspect habitual
                :modal-strength full-affirmative
                    :temporal (s21t1 / tenkrát)
                    :clausal-marker (s21i1 / i)
                    :temporal (s21d2 / date-entity
                        :weekday (s21s2 / sobota)
                    :clausal-marker (s21i2 / i)))
                :ARG1 (s21e1 / event
            :aspect habitual
            :modal-strength full-affirmative)
        :ARG2 (s21d3 / date-interval
            :op1 (s21d4 / date-entity)
            :op2 (s21d5 / date-entity
                :weekday s21s2))))

### Example 3 (pdtsc_093_3.02-A-s1-s25, sentence 10)

Sentence: Taky jsem si jí vážil .

(s10s1 / say-91
        :aspect activity
        :modal-strength full-affirmative
:ARG0 (s10e2 / person
              :refer-number singular
              :refer-person 1st)
:ARG2 (s10e1 / person
              :refer-number singular
              :refer-person 2nd)
:ARG1 (s10v1 / vážit-si-001
        :clausal-marker (s10t1 / taky)
        :aspect state
        :modal-strength full-affirmative
        :quote s10s1
        :ARG0 s10e2
        :ARG1 (s10e3 / thing
            :refer-number singular)))

### Example 4 (pdtsc_146_2.05-B-s1-s25, sentence 9)

Sentence: Dřív to bylo jednou za dva roky , teď je to každý rok .

(s9s1 / say-91
    :aspect state
        :modal-strength full-affirmative
        :ARG0 (s9p1 / person
            :refer-number singular
        :refer-person 1st)
    :ARG2 (s9p2 / person
        :refer-number singular
        :refer-person 2nd)
    :ARG1 (s9a1 / and
            :op1 (s9h1 / have-frequency-91
                :aspect state
                :modal-strength full-affirmative
                :quote s9s1
                :ARG1 (s9e1 / event
                    :aspect habitual
                        :modal-strength full-affirmative)
                    :ARG2 (s9r3 / rate-entity-91
                    :ARG3 (s9t2 / temporal-quantity
                                :quant 2
                                :unit (s9r1 / rok)))
                    :temporal (s9d2 / dřív))
                   :op2 (s9h2 / have-frequency-91
                :aspect state
                :modal-strength full-affirmative
                :quote s9s1
                :ARG1 s9e1
                    :ARG2 (s9r4 / rate-entity-91
                    :ARG3 (s9t3 / temporal-quantity
                        :quant 1
                                :unit s9r1))
                    :temporal (s9t4 / teď))))

### Example 5 (wsj0013.cz-A-all, sentence 2)

Sentence: Tento tah ve hře o společnost PS of New Hampshire , která také předložila plán vnitřní reorganizace podle kapitoly 11 konkurzního řízení , podle něhož by zůstala nezávislou společností , zanechává jako zbývající externí zájemce společnosti United Illuminating Co . a Northeast Utilities .

(s2z1 / zanechávat-001
        :aspect habitual
        :modal-strength full-affirmative
        :ARG0 (s2t1 / event
                      :refer-number singular
                      :aspect performance
                      :modal-strength full-affirmative
                      :result-of (s2t4 / táhnout-010
                                         :aspect performance
                                         :modal-strength full-affirmative
                                         :ARG0 (s2e0 / entity)
                                         :ARG1 (s2e4 / entity))
                      :mod (s2t2 / tento)
                      :mod (s2h1 / event
                                   :refer-number singular
                                   :aspect process
                                   :modal-strength full-affirmative
                                   :ARG1-of (s2h2 /  hrát-001
                                                 :aspect activity
                                                 :modal-strength full-affirmative
                                                 :ARG0 s2e0
                                                 :ARG3 (s2s1 / společnost
                                                               :refer-number singular
                                                               :name (s2x1 / name :op1 "PS" :op2 "of" :op3 "New" :op4 "Hampshire")
                                                               :ARG0-of (s2p2 / předložit-001
                                                                    :aspect performance
                                                                    :modal-strength full-affirmative
                                                                    :clausal-marker (s2t3 / také)
                                                                    :ARG1 (s2p3 / thing
                                                                                  :refer-number singular
                                                                                  :regard (s2k1 / kapitola
                                                                                                  :refer-number singular
                                                                                                  :ord (s2o1 / ordinal-entity
                                                                                                               :value 11)
                                                                                                  :part (s2r2 / řízení
                                                                                                                :refer-number singular
                                                                                                                :aspect process
                                                                                                                :modal-strength full-affirmative
                                                                                                                :mod (s2k2 / konkurzní)))))
                                                               :ARG1-of (s2z2 / zůstat-002
                                                                                :aspect state
                                                                                :modal-strength neutral-affirmative
                                                                                :quote s2p3
                                                                                :ARG2 (s2s2 / společnost
                                                                                              :refer-number singular
                                                                                              :mod (s2z3 / závislý
                                                                                                           :polarity -)))
                                                               :ARG0-of (s2p5 / plánovat-001
                                                                                :aspect performance
                                                                                :modal-strength full-affirmative
                                                                                :result s2p3
                                                                                :ARG1 (s2r1 / event
                                                                                              :refer-number singular
                                                                                              :aspect process
                                                                                              :modal-strength full-affirmative
                                                                                              :mod (s2v1 / vnitřní)))
                                                               :ARG0-of (s2r3 / reorganizovat-001
                                                                                :aspect activity
                                                                                :modal-strength full-affirmative
                                                                                :result-of s2r1)
                                                               :result s2r3))))
       :ARG2 (s2p4 / place)
       :ARG1 (s2a1 / and
                      :op1 (s2s3 / společnost
                                   :refer-number singular
                                   :name (s2x5 / name :op1 "United" :op2 "Illuminating" :op3 "Co."))
                      :op2 (s2s4 / společnost
                                   :refer-number singular
                                   :name (s2x7 / name :op1 "Northeast" :op2 "Utilities"))
                      :mod (s2z4 / entity
                                  :refer-number plural
                                  :ARG0-of (s2z6 / zajímat-se-001
                                         :aspect state
                                         :modal-strength full-affirmative
                                         :ARG1 s2s1)
                                         :ARG1-of (s2z5 / zbývat-001
                                                :aspect state
                                                :modal-strength full-affirmative
                                                :ARG2 s2h1)
                                  :mod (s2e3 / externí))))

### Example 6 (wsj0072.cz-B-s1-s10, sentence 3)

Sentence: " Ekonomika jasně zpomaluje , " říká Robert Black , prezident richmondské Federální rezervní banky .

(s3r1 / říkat-007
    :aspect performance
    :modal-strength full-affirmative
        :ARG1 (s3z1 / zpomalovat-002
            :aspect activity
        :modal-strength full-affirmative
        :quote s3r1
            :ARG1 (s3e2 / ekonomika
                :refer-number singular)
            :manner (s3j1 / jasně))
        :ARG0 (s3p2 / person
            :refer-number singular
            :name (s3n1 / name
                :op1 "Robert"
                :op2 "Black")
            :ARG1-of (s3h1 / have-org-role-91
                :aspect state
        :modal-strength full-affirmative
                :ARG3 (s3p1 / prezident
                    :refer-number singular)
                :ARG2 (s3o1 / organization
                    :refer-number singular
                    :name (s3n2 / name
                        :op1 "Federální"
                        :op2 "rezervní"
                        :op3 "banka")
                    :place (s3h2 / human-settlement
                        :name (s3n3 / name
                            :op1 "Richmond"))))))

### Example 7 (wsj0013.cz-A-all, sentence 7)

Sentence: " Když jsme zvažovali zvýšení nabídky , rizika pro příštích pět let se zdála být značná a přetrvávající a výnosy se zdály být hodně vzdálené .

(s7s1 / say-91
        :aspect performance
        :modal-strength full-affirmative
        :ARG0 (s7p1 / person
                      :refer-number singular
                      :refer-person 3rd)
        :ARG1 (s7a1 / and
                      :op1 (s7z1 / zdát-se-001
                                   :aspect state
                                   :modal-strength full-affirmative
                                   :quote s7s1
                                   :ARG0 (s7p2 / person
                                                 :refer-number plural
                                                 :refer-person 1st)
                                   :ARG1 (s7r1 / riziko
                                                 :refer-number plural
                                                 :mod (s7r2 / rok
                                                              :quant 5
                                                              :mod (s7p4 / příští)))
                                   :ARG2 (s7b1 / have-mod-091
                                                 :aspect state
                                                 :modal-strength partial-affirmative
                                                 :ARG1 s7r1
                                                 :ARG2 (s7a2 / and
                                                               :op1 (s7z4 / značný)
                                                               :op2 (s7p3 / přetrvávat-001
                                                                            :aspect state
                                                                            :modal-strength partial-affirmative
                                                                            :ARG0 s7r1)))
                                   :temporal (s7z2 / zvažovat-002
                                                     :aspect activity
                                                     :modal-strength full-affirmative
                                                     :ARG0 s7p2
                                                     :ARG2 (s7z3 / zvýšit-001
                                                                   :aspect performance
                                                                   :modal-strength neutral-affirmative
                                                                   :ARG0 s7p2
                                                                   :ARG1 (s7n2 / thing
                                                                                 :refer-number singular
                                                                                 :ARG1-of (s7n1 /  nabídnout-001
                                                                                                   :aspect performance
                                                                                                   :modal-strength neutral-affirmative
                                                                                                   :ARG0 s7p2)))))
                      :op2 (s7z5 / zdát-se-001
                                   :aspect state
                                   :modal-strength full-affirmative
                                   :ARG0 s7p2
                                   :ARG1 (s7v1 / výnos
                                                 :refer-number plural)
                                   :ARG2 (s7b2 / have-mod-091
                                                 :aspect state
                                                 :modal-strength partial-affirmative
                                                 :ARG1 s7v1
                                                 :ARG2 (s7v2 / vzdálený
                                                               :extent (s7h1 / hodně)))
                                   :temporal s7z2)))

Document-level relations among its own nodes: (s7p2 :subset-of s7p1)

### Example 8 (pdtsc_146_2.05-B-s1-s25, sentence 6)

Sentence: Hlavně , že jsme si mohli sednout .

(s6s2 / say-91
    :aspect state
        :modal-strength full-affirmative
        :ARG0 (s6p1 / person
            :refer-number singular
        :refer-person 1st)
    :ARG2 (s6p2 / person
        :refer-number singular
        :refer-person 2nd)
    :ARG1 (s6h2 / have-mod-91
        :aspect state
        :modal-strength full-affirmative
        :quote s6s2
            :ARG2 (s6h1 / hlavní)
            :ARG1 (s6s1 / sednout-si-002
                    :modal-strength neutral-affirmative
                    :aspect performance
                    :ARG1 (s6p3 / person
                        :refer-number plural))))

Document-level relations among its own nodes: (s6p1 :subset-of s6p3)

### Example 9 (wsj0013.cz-A-all, sentence 11)

Sentence: " To přitahuje pozornost . . .

(s11s1 / say-91
        :aspect performance
        :modal-strength full-affirmative
        :ARG0 (s11p3 / person
                       :refer-number singular
                       :refer-person 3rd)
        :ARG1 (s11p1 / přitahovat-001
                       :aspect activity
                       :modal-strength full-affirmative
                       :quote s11s1
                       :ARG0 (s11t1 / event
                                      :refer-number singular)
                       :ARG1 (s11p2 / pozornost
                                      :refer-number singular)))

### Example 10 (pdtsc_093_3.02-A-s1-s25, sentence 25)

Sentence: A ta sestra , Jitka se jmenovala , ta zemřela .

(s25s1 / say-91
        :aspect activity
        :modal-strength full-affirmative
:ARG0 (s25e1 / person
              :refer-number singular
              :refer-person 1st)
:ARG2 (s25e2 / person
              :refer-number singular
              :refer-person 2nd)
:ARG1 (s25z1 / zemřít-001
         :aspect performance
         :modal-strength full-affirmative
         :quote s25s1
         :clausal-marker (s25a1 / a)
         :ARG1 (s25s2 / person
                        :refer-number singular
                        :ARG2-of (s25h1 / have-rel-role-92
                                          :aspect state
                                          :modal-strength full-affirmative
                                          :ARG1 (s25p1 / person
                                                         :refer-number singular
                                                         :refer-person 1st)
                                          :ARG4 (s25s3 / sestra))
                        :mod (s25t1 / ten)
                        :parenthesis (s25j1 / jmenovat-se-001
                                              :aspect state
                                              :modal-strength full-affirmative
                                              :quote s25s1
                                              :ARG2 (s25j2 / Jitka)
                                              :ARG1 s25s1))))

### A passage with its document-level relations (ln94210_111-A-all, sentences 1-5)

Input:

1	Vážení čtenáři , je tomu právě rok , kdy jsme vám oznamovali nepopulární informaci , že se cena našich novin zvyšuje .
2	Celý rok jsme přečkali bez změny ceny , nepočítáme - li zvýšení v souvislosti se zařazením barevného televizního magazínu Duha jako přílohy LN .
3	Nyní však musíme do ceny deníku promítnout zvýšení nákladů , které v průběhu roku nastalo .
4	Od posledního čtvrtletí letošního roku budou proto Lidové noviny stát od pondělka do čtvrtka pět korun a v sobotu šest korun .
5	Cena pátečního vydání ( 6.50 ) zůstává .

Answer:

# ::snt 1
# sentence level graph:
(s1p0 / publication-91
:ARG3 (s1s1 / say-91
              :aspect activity
              :modal-strength full-affirmative
              :ARG0 (s1p1 / person
                    :refer-number plural
                    :refer-person 1st)
              :ARG2 (s1p2 / person
                            :refer-number plural
                            :refer-person 2nd
                            :ARG0-of (s1c1 / číst-002
                                             :aspect habitual
                                             :modal-strength full-affirmative
                                             :ARG1 (s1n1 / noviny
                                                           :refer-number singular
                                                           :possessor s1p1))
                                :mod (s1v1 / vážený))
              :ARG1 (s1h1 / have-temporal-91
                         :aspect state
                         :modal-strength full-affirmative
                         :quote s1s1
                         :vocative s1p2
                         :ARG1 (s1o1 / oznamovat-002
                                      :aspect performance
                                      :modal-strength full-affirmative
                                      :ARG0 s1p1
                                      :ARG1 (s1i1 / informace
                                                    :refer-number singular
                                                    :mod (s1p5 / populární
                                                                 :polarity -)
                                                    :ARG1-of (s1i2 / identity-91
                                                                     :aspect state
                                                                     :modal-strength full-affirmative
                                                                     :ARG2 (s1z1 / zvyšovat-001
                                                                                   :aspect activity
                                                                                   :modal-strength full-affirmative
                                                                                   :ARG0 s1p1
                                                                                   :ARG1 (s1c2 / cena
                                                                                                 :refer-number singular
                                                                                                 :part s1n1))))
                                      :ARG2 s1p2)
                         :ARG2 (s1r1 / rok
                                       :refer-number singular
                                       :mod (s1p4 / právě)))))

# ::snt 2
# sentence level graph:
(s2s1 / say-91
        :aspect activity
        :modal-strength full-affirmative
:ARG1 (s2p1 / přečkat-001
        :aspect performance
        :modal-strength full-affirmative
        :quote s2s1
        :ARG0 (s2p0 / person
                     :refer-number plural
                     :refer-person 1st)
        :ARG1 (s2r1 / rok
                      :refer-number singular
                      :mod (s2c1 / celý))
        :manner (s2z1 / změnit-001
                        :aspect performance
                        :modal-strength full-negative
                        :polarity -
                        :ARG0 s2p0
                        :ARG1 (s2c2 / cena
                                      :refer-number singular))
        :condition (s2p2 / počítat-006
                           :aspect activity
                           :modal-strength full-negative
                           :polarity -
                           :ARG0 s2p0
                           :ARG1 (s2z2 / zvýšit-001
                                         :aspect performance
                                         :modal-strength full-affirmative
                                         :ARG0 s2p0
                                         :ARG1 s2c2
                                         :stimulus (s2z3 / zařadit-001
                                                           :aspect performance
                                                           :modal-strength full-affirmative
                                                           :ARG0 s2p0
                                                           :ARG1 (s2m1 / magazín
                                                                         :name (s2n1 / name :op1 "Duha")
                                                                         :mod (s2t1 / televizní)
                                                                         :mod (s2b1 / barevný)
                                                                         :refer-number singular)
                                                           :ARG2 (s2n2 / news-media
                                                                         :name (s2n3 / name :op1 "LN"))
                                                           :manner (s2p3 / příloha
                                                                           :mod-of s2m1
                                                                           :part s2n2))))))

# ::snt 3
# sentence level graph:
(s3s1 / say-91
        :aspect activity
        :modal-strength full-affirmative
:ARG1 (s3p1 / promítnout-002
        :aspect performance
        :modal-strength full-affirmative
        :quote s3s1
        :clausal-marker (s3v1 / však)
        :ARG0 (s3p / person
                     :refer-number plural
                     :refer-person 1st)
        :ARG2 (s3c1 / cena
                      :refer-number singular
                      :part (s3d1 / deník
                                    :refer-number singular))
        :temporal (s3n1 / nyní)
        :ARG1 (s3z1 / zvýšit-se-001
                      :aspect performance
                      :modal-strength full-affirmative
                      :ARG1 (s3n2 / náklad
                                    :refer-number plural)
                      :ARG1-of (s3n3 / nastat-001
                                       :aspect performance
                                       :modal-strength full-affirmative
                                       :temporal (s3r1 / rok
                                                         :refer-number singular)))))

# ::snt 4
# sentence level graph:
(s4s / say-91
        :aspect activity
        :modal-strength full-affirmative
:ARG1 (s4a1 / and
            :op1 (s4s1 / stát-014
                      :aspect state
                      :modal-strength full-affirmative
                      :quote s4s
                      :clausal-marker (s4p1 / proto)
                      :temporal (s4c1 / date-entity
                                        :quarter 4
                                        :year (s4l1 / letošní))
                      :ARG1 (s4n1 / news-media
                                   :refer-number singular
                                   :name (s4n2 / name :op1 "Lidové" :op2 "noviny"))
                      :ARG2 (s4k1 / monetary-quantity
                             :quant 5
                             :unit (s4k2 / koruna))
                      :temporal (s4r2 / date-interval
                                        :op1 (s4d1 / date-entity :weekday (s4p2 / pondělí))
                                        :op2 (s4d2 / date-entity :weekday (s4c2 / čtvrtek))))
            :op2 (s4s2 / stát-014
                      :aspect state
                      :modal-strength full-affirmative
                      :quote s4s
                      :clausal-marker s4p1
                      :temporal s4c1
                      :ARG1 s4n1
                      :ARG2 (s4k3 / monetary-quantity
                                    :quant 6
                                    :unit s4k2)
                      :temporal (s4d3 / date-entity :weekday (s4s3 / sobota)))))

# ::snt 5
# sentence level graph:
(s5s1 / say-91
        :aspect activity
        :modal-strength full-affirmative
:ARG1 (s5z1 / zůstávat-004
        :aspect state
        :modal-strength full-affirmative
        :quote s5s1
        :ARG1 (s5c1 / cena
                      :refer-number singular
                      :part (s5v1 / vydání
                                    :refer-number singular
                                    :mod (s5p1 / date-entity
                                                 :weekday (s5p2 / pátek))
                                    :mod (s5n1 / noviny
                                                 :refer-number singular))
                                    :ARG1-of (s5i1 / identity-91
                                                     :aspect state
                                                     :modal-strength full-affirmative
                                                           :ARG2 (s5x1 / monetary-quantity
                                                                         :quant 6.5
                                                                         :unit (s5k2 / koruna))))))

# document level relations:
(d / document
    :coref ((s1s1 :same-event s2s1)
        (s1p1 :same-entity s2p0)
        (s1c2 :same-entity s2c2)
        (s1r1 :same-entity s2r1)
        (s1n1 :same-entity s2n2)
        (s2s1 :same-event s3s1)
        (s2p0 :same-entity s3p)
        (s2r1 :same-entity s3r1)
        (s2n2 :same-entity s3d1)
        (s2c2 :same-entity s3c1)
        (s3s1 :same-event s4s)
        (s3r1 :subset-of s4c1)
        (s3d1 :same-entity s4n1)
        (s4s :same-event s5s1)
        (s3c1 :same-entity s5c1)
        (s4n1 :same-entity s5n1)
        (s4k2 :same-entity s5k2)))
