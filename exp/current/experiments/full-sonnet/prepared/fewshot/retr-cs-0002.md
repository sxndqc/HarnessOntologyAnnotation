### Example 1 (pdtsc_146_2.05-B-s1-s25, sentence 12)

Sentence: Zrovna tadyhleta vepředu vlevo s tím šátkem .

(s12s1 / say-91
    :aspect state
        :modal-strength full-affirmative
        :clausal-marker (s12z1 / zrovna)
        :ARG0 (s12p1 / person
            :refer-number singular
        :refer-person 1st)
    :ARG2 (s12p2 / person
        :refer-number singular
        :refer-person 2nd)
    :ARG1 (s12p3 / person
        :refer-number singular
            :mod (s12t1 / tadyhleten)
            :ARG1-of (s12h1 / have-place-91
                :aspect state
                :modal-strength full-affirmative
                :quote s12s1
                :ARG2 (s12a1 / and
                    :op1 (s12v1 / vepředu)
                        :op2 (s12v2 / vlevo)))
                :ARG1-of (s12h2 / have-91
                    :aspect state
                :modal-strength full-affirmative
                :quote s12s1
                    :ARG2 (s12s2 / šátek
                        :mod (s12t2 / ten)
                            :refer-number singular))
                :ARG1-of (s12e1 / event
                    :aspect habitual
            :modal-strength full-negative
            :polarity -
                    :quote  s12s1)))

### Example 2 (wsj0013.cz-A-all, sentence 18)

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

### Example 3 (pdtsc_093_3.02-A-s1-s25, sentence 25)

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

### Example 4 (pdtsc_146_2.05-B-s1-s25, sentence 20)

Sentence: Od pondělka asi do pátku nebo do soboty .

(s20s1 / say-91
    :aspect activity
        :modal-strength full-affirmative
        :ARG0 (s20p1 / person
            :refer-number singular
        :refer-person 1st)
    :ARG2 (s20p2 / person
        :refer-number singular
        :refer-person 2nd)
    :ARG1 (s20h1 / have-duration-91
        :aspect state
        :modal-strength full-affirmative
        :quote s20s1
        :ARG1 (s20e1 / event
            :aspect habitual
            :modal-strength full-affirmative)
        :ARG2 (s20d1 / date-interval
            :op1 (s20d2 / date-entity
                :weekday (s20p3 / pondělí))
            :op2 (s20o1 / or
                :mod (s20a1 / asi)
                :op1 (s20d3 / date-entity
                    :weekday (s20p4 / pátek))
                :op2 (s20d4 / date-entity
                    :weekday (s20s2 / sobota))))))

### Example 5 (pdtsc_146_2.05-B-s1-s25, sentence 22)

Sentence: Na jiné brigády , jako byla pomoc při okopávání nebo sklízení brambor a tak , jsme chodili jenom na dny .

(s22s1 / say-91
    :aspect activity
        :modal-strength full-affirmative
        :ARG0 (s22p1 / person
            :refer-number singular
        :refer-person 1st)
    :ARG2 (s22p2 / person
        :refer-number singular
        :refer-person 2nd)
    :ARG1 (s22c1 / chodit-006
        :aspect habitual
                :modal-strength full-affirmative
                :quote s22s1
        :ARG0 (s22p3 / person
            :refer-number plural
            :refer-person 1st)
        :ARG1 (s22b1 / brigáda
                        :mod (s22j1 / jiný)
                        :refer-number plural
                        :example (s22a1 / and
                                :op1 (s22p4 / pomáhat-003
                                    :aspect habitual
                                    :modal-strength full-affirmative
                                    :ARG0 s22p3
                                    :ARG1 (s22o1 / or
                                            :op1 (s22o2 / okopávat-001
                                                :aspect habitual
                                            :modal-strength full-affirmative
                                            :ARG0 s22p3
                                            :ARG1 (s22b3 / brambora
                                                        :refer-number plural))
                                                :op2 (s22s2 / sklízet
                                                :aspect habitual
                                            :modal-strength full-affirmative
                                            :ARG0 s22p3
                                            :ARG1 s22b3)))
                            :op2 (s22t1 / thing)))
                :duration (s22t2 / temporal-quantity
                    :unit (s22d1 / den
                        :refer-number plural))
                    :mod (s22j2 / jenom)))

### Example 6 (wsj0072.cz-B-s1-s10, sentence 5)

Sentence: Nicméně Guffey i Black tvrdí , že zpomalení zatím není důvodem k obavám .

(s5t1 / tvrdit-002
    :aspect activity
    :modal-strength full-affirmative
        :clausal-marker (s5n1 / nicméně)
        :ARG0 (s5a1 / and
            :op1 (s5p1 / person
                :name (s5n2 / name
                    :op1 "Guffey")
                :refer-number singular)
            :op2 (s5p2 / person
                :name (s5n3 / name
                    :op1 "Black")
                :refer-number singular))
        :ARG1 (s5i1 / identity-91
            :aspect state
            :modal-strength full-negative
            :polarity -
            :quote s5t1
            :ARG1 (s5z1 / zpomalit-002
                :aspect performance
                :modal-strength full-affirmative
                :ARG1 (s5t2 / thing))
            :temporal (s5z2 / zatím)
            :ARG2 (s5d1 / důvod
                :mod (s5o1 / obávat-se-001
                    :aspect state
                    :modal-strength full-affirmative)
                :refer-number singular)))

### Example 7 (pdtsc_146_2.05-B-s1-s25, sentence 2)

Sentence: Hlavně večery a tak dále byly prima .

(s2s1 / say-91
    :aspect activity
    :modal-strength full-affirmative
    :ARG0 (s2p1 / person
        :refer-number singular
        :refer-person 1st)
    :ARG2 (s2p2 / person
        :refer-number singular
        :refer-person 2nd)
    :ARG1 (s2h2 / have-mod-91
        :quote s2s1
        :aspect state
        :modal-strength full-affirmative
        :clausal-marker (s2h1 / hlavně)
        :ARG1 (s2a1 / and
                    :op1 (s2v1 / večer
                        :refer-number plural)
                    :op2 (s2t1 / thing
                        :refer-number plural)
                :ARG2 (s2p3 / prima))))

### Example 8 (pdtsc_146_2.05-B-s1-s25, sentence 18)

Sentence: Na jak dlouho jste jezdili ?

(s18s1 / say-91
    :aspect activity
        :modal-strength full-affirmative
        :ARG0 (s18p1 / person
            :refer-number singular
        :refer-person 1st)
    :ARG2 (s18p2 / person
        :refer-number singular
        :refer-person 2nd)
    :ARG1 (s18h1 / have-duration-91
        :ARG1 (s18j1 / jezdit-002
            :aspect habitual
            :modal-strength full-affirmative
            :ARG0 (s18p3 / person
                :refer-number plural
                    :refer-person 2nd)
                :ARG1 (s18t1 / thing))
            :ARG2 (s18u1 / umr-unknown)
            :aspect state
            :modal-strength neutral-affirmative
        :quote s18s1
        :mode interrogative))

Document-level relations among its own nodes: (s18p3 :subset-of s18p2)

### Example 9 (pdtsc_093_3.02-A-s1-s25, sentence 11)

Sentence: Podíváme se na další fotku .

(s11s1 / say-91
        :aspect activity
        :modal-strength full-affirmative
:ARG0 (s11e1 / person
              :refer-number singular
              :refer-person 1st)
:ARG2 (s11e2 / person
              :refer-number singular
              :refer-person 2nd)
:ARG1 (s11p1 / podívat-se-001
        :aspect performance
        :modal-strength full-affirmative
        :quote s11s1
        :ARG0 (s11e3 / person
                       :refer-number plural
                       :refer-person 1st)
        :ARG1 (s11f1 / fotka
                       :refer-number singular
                       :mod (s11d1 / další))))

Document-level relations among its own nodes: (s11e3 :subset-of s11e1) (s11e3 :subset-of s11e2)

### Example 10 (pdtsc_146_2.05-B-s1-s25, sentence 7)

Sentence: Vídáte se ?

(s7s1 / say-91
    :aspect state
        :modal-strength full-affirmative
        :ARG0 (s7p1 / person
            :refer-number singular
        :refer-person 1st)
    :ARG2 (s7p2 / person
        :refer-number singular
        :refer-person 2nd)
    :ARG1 (s7v1 / vídat-001
        :quote s7s1
        :aspect activity
        :modal-strength neutral-affirmative
        :mode interrogative
              :polarity umr-unknown
              :ARG0 (s7p3 / person
                  :refer-number plural
                  :refer-person 2nd)
        :ARG1 s7p3))

Document-level relations among its own nodes: (s7p3 :subset-of s7p2)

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
