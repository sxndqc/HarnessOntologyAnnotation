### Example 1 (pdtsc_146_2.05-B-s1-s25, sentence 15)

Sentence: To byli , ten vlevo i ten v prostředku vzadu , zřejmě nějací lesáci , co nás trošku dirigovali .

(s15s1 / say-91
    :aspect state
        :modal-strength full-affirmative
        :ARG0 (s15p1 / person
            :refer-number singular
        :refer-person 1st)
    :ARG2 (s15p2 / person
        :refer-number singular
        :refer-person 2nd)
    :ARG1 (s15i1 / identity-91
        :aspect state
        :modal-strength partial-affirmative
        :clausal-marker (s15z1 / zřejmě)
        :quote s15s1
            :ARG1 (s15a1 / and
                :op1 (s15p4 / person
                    :refer-number singular
                    :ARG1-of (s15h1 / have-place-91
                        :aspect state
                :modal-strength full-affirmative
                        :ARG2 (s15v1 / vlevo)))
                :op2 (s15p5 / person
                    :refer-number singular
                    :ARG1-of (s15h2 / have-place-91
                        :aspect state
                :modal-strength full-affirmative
                        :ARG2 (s15a2 / and
                            :op1 (s15p3 / prostředek
                                :refer-number singular)
                            :op2 (s15v2 / vzadu)))))
            :ARG2 (s15l1 / lesák
                :mod (s15n1 / nějaký)
                :refer-number plural
                :ARG0-of (s15d1 / dirigovat-002
                    :aspect activity
                    :modal-strength full-affirmative
                    :ARG1 (s15p6 / person
                            :refer-number plural
                            :refer-person 1st)
                    :extent (s15t4 / trošku)))))

Document-level relations among its own nodes: (s15p6 :subset-of s15p1)

### Example 2 (pdtsc_093_3.02-A-s1-s25, sentence 20)

Sentence: Nejmenovali jsme jménem , ale vždycky přezdívkou .

(s20s1 / say-91
        :aspect activity
        :modal-strength full-affirmative
:ARG0 (s20e1 / person
              :refer-number singular
              :refer-person 1st)
:ARG2 (s20e2 / person
              :refer-number singular
              :refer-person 2nd)
:ARG1 (s20b1 / but-91
        :ARG1 (s20j1 / jmenovat-004
                       :aspect habitual
                       :modal-strength full-negative
                       :polarity -
                       :quote s20s1
                       :ARG0 (s20e3 / person
                                      :refer-number plural
                                      :refer-person 1st)
                       :ARG1 s20e3
                       :ARG2 (s20j2 / jméno
                                      :refer-number singular))
        :ARG2 (s20j3 / jmenovat-004
                       :aspect habitual
                       :modal-strength full-affirmative
                       :quote s20s1
                       :ARG0 s20e3
                       :ARG1 s20e3
                       :ARG2 (s20p1 / přezdívka
                                      :refer-number singular)
                       :frequency (s20v1 / vždycky))))

Document-level relations among its own nodes: (s20e3 :subset-of s20e1)

### Example 3 (pdtsc_146_2.05-B-s1-s25, sentence 8)

Sentence: To je prakticky ta třída , se kterou se scházím teď každý rok .

(s8s1 / say-91
    :aspect state
        :modal-strength full-affirmative
        :ARG0 (s8p1 / person
            :refer-number singular
        :refer-person 1st)
    :ARG2 (s8p2 / person
        :refer-number singular
        :refer-person 2nd)
    :ARG1 (s8i1 / identity-91
        :quote s8s1
        :aspect state
        :modal-strength full-affirmative
        :clausal-marker (s8p3 / prakticky)
        :ARG1 (s8t1 / ten
                    :refer-number singular)
                :ARG2 (s8t2 / třída
                    :mod (s8t3 / ten)
                    :refer-number singular
                    :ARG1-of (s8s2 / scházet-se-001
                        :aspect habitual
                        :modal-strength full-affirmative
                        :ARG0 s8p1
                        :temporal (s8t4 / teď)
                        :frequency (s8r2 / rate-entity-91
                            :ARG3 (s8t5 / temporal-quantity
                                    :quant 1
                                    :unit (s8r1 / rok)))))))

### Example 4 (wsj0013.cz-A-all, sentence 13)

Sentence: Wilbur Ross Jr . ze společnosti Rothschild Inc . , finanční poradce držitelů akcií problémové společnosti , řekl , že ústup společnosti New England Electric by mohl urychlit reorganizační proces .

(s13r1 / říci-008
         :aspect performance
         :modal-strength full-affirmative
         :ARG2 (s13e1 / person
                        :refer-number plural
                        :refer-person 3rd)
         :ARG0 (s13r2 / person
                        :refer-number singular
                        :name (s13n3 /name :op1 "Wilbur" :op2 "Ross" :op3 "Jr.")
                        :part (s13s1 / společnost
                                       :name (s13n1 / name :op1 "Rothschild" :op2 "Inc."))
                        :ARG1-of (s13i1 / have-role-91
                                         :aspect state
                                         :modal-strength full-affirmative
                                         :ARG2 (s13p1 / person
                                                        :refer-number singular
                                                        :ARG0-of (s13r4 / radit-001
                                                                          :aspect habitual
                                                                          :modal-strength full-affirmative
                                                                          :ARG1 (s13d1 / person
                                                                                         :refer-number plural
                                                                                         :ARG0-of (s13d2 / držet-005
                                                                                                           :aspect state
                                                                                                           :modal-strength full-affirmative
                                                                                                           :ARG1 (s13a1 / akcie
                                                                                                                          :refer-number plural
                                                                                                                          :mod (s13s2 / společnost
                                                                                                                                        :refer-number singular
                                                                                                                                        :mod (s13p2 / problémový)))))
                                                                          :ARG2 (s13t1 / thing))
                                                        :mod (s13f1 / finanční))))
          :ARG1 (s13u1 / urychlit-001
                         :quote s13r1
                         :aspect performance
                         :modal-strength neutral-affirmative
                         :ARG0 (s13u2 / ustoupit-002
                                        :aspect performance
                                        :modal-strength full-affirmative
                                        :ARG0 (s13s3 / společnost
                                                       :refer-number singular
                                                       :name (s13n2 / name :op1 "New" :op2 "England" :op3 "Electric"))
                                        :source (s13r5 / řízení
                                                         :refer-number singular
                                                         :aspect process
                                                         :modal-strength full-affirmative))
                         :ARG1 (s13p3 / proces
                                        :refer-number singular
                                        :aspect process
                                        :modal-strength full-affirmative
                                        :mod (s13r3 / reorganizační))))

### Example 5 (pdtsc_093_3.02-A-s1-s25, sentence 13)

Sentence: Tohleto je junácký tábor ve Vrbicích u Stříbra v roce 1970 , kde jsem dělal vedoucího oddílu .

(s13s1 / say-91
        :aspect activity
        :modal-strength full-affirmative
:ARG0 (s13e1 / person
              :refer-number singular
              :refer-person 1st)
:ARG2 (s13e2 / person
              :refer-number singular
              :refer-person 2nd)
:ARG1 (s13b1 / identity-91
         :aspect state
         :modal-strength full-affirmative
         :quote s13s1
         :ARG1 (s13t1 / thing
                        :refer-number singular)
         :ARG2 (s13t2 / tábor
                       :refer-number singular
                       :mod (s13j1 / organization
                                     :name (s13n3 / name :op1 "Junák"))
                       :place (s13v1 / human-settlement
                                       :name (s13n1 / name :op1 "Vrbice")
                                       :place (s13s2 / human-settlement
                                                       :name (s13n2 / name :op1 "Stříbro")))
                       :temporal (s13r1 / date-entity
                                          :year 1970)
                       :ARG2-of (s13d1 / have-org-role-91
                                          :aspect state
                                          :modal-strength full-affirmative
                                          :ARG1 s13e1
                                          :ARG3 (s13v2 / vedoucí
                                                  :mod (s13o1 / oddíl
                                                  :refer-number singular))))))

### Example 6 (pdtsc_146_2.05-B-s1-s25, sentence 22)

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

### Example 8 (pdtsc_146_2.05-B-s1-s25, sentence 10)

Sentence: To jsou maturanti , kteří pravidelně jezdí na ty srazy .

(s10s1 / say-91
    :aspect state
        :modal-strength full-affirmative
        :ARG0 (s10p1 / person
            :refer-number singular
        :refer-person 1st)
    :ARG2 (s10p2 / person
        :refer-number singular
        :refer-person 2nd)
    :ARG1 (s10i1 / identity-91
        :aspect state
            :modal-strength full-affirmative
            :quote s10s1
        :ARG1 (s10t1 / ten
                   :refer-number singular)
            :ARG2 (s10p3 /person
                :refer-number plural
                :ARG1-of (s10m1 / maturovat-001
                    :aspect performance
                    :modal-strength full-affirmative)
                 :ARG0-of (s10j1 / jezdit-002
                     :aspect habitual
                    :modal-strength full-affirmative
                        :frequency (s10p4 / pravidelně)
                        :ARG1 (s10s2 / sraz
                                :mod (s10t2 / ten)
                                :refer-number plural)))))

### Example 9 (pdtsc_146_2.05-B-s1-s25, sentence 1)

Sentence: Vždycky ale byla velká legrace .

(s1s1 / say-91
    :aspect activity
    :modal-strength full-affirmative
    :ARG0 (s1p1 / person
        :refer-number singular
        :refer-person 1st)
    :ARG2 (s1p2 / person
        :refer-number singular
        :refer-person 2nd)
    :ARG1 (s1e1 / exist-91
        :quote s1s1
            :frequency (s1v1 / vždycky)
            :clausal-marker (s1a1 / ale)
            :ARG1 (s1l1 / legrace
                    :mod (s1v2 / velký
                    :refer-number singular))
            :aspect state
            :modal-strength full-affirmative))

### Example 10 (pdtsc_093_3.02-A-s1-s25, sentence 23)

Sentence: Já jsem byl .

(s23s1 / say-91
        :aspect activity
        :modal-strength full-affirmative
:ARG0 (s23e1 / person
              :refer-number singular
              :refer-person 1st)
:ARG2 (s23e2 / person
              :refer-number singular
              :refer-person 2nd)
:ARG1 (s23b1 / identity-91
         :aspect state
         :modal-strength full-affirmative
         :quote s23s1
         :ARG1 s23e1
         :ARG2 (s23e3 / umr-empty)))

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
