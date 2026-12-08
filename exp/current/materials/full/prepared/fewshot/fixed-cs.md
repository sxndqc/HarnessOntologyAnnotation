### Example 1 (wsj0072.cz-B-s1-s10, sentence 4)

Sentence: " Jestliže se podíváte na třetí čtvrtletí vykazující zhruba 2.5 % růst , ve čtvrtém čtvrtletí vidím jisté zpomalení , " souhlasí prezident kansaské Federální rezervní banky Roger Guffey .

(s4s2 / say-91
    :aspect activity
    :modal-strength full-affirmative
    :ARG0 (s4p4 / person
            :name (s4n1 / name
                :op1 "Roger"
                :op2 "Guffey")
            :refer-number singular
            :ARG1-of (s4h1 / have-org-role-91
                :aspect state
            :modal-strength full-affirmative
                    :ARG3 (s4p1 / prezident
                        :refer-number singular)
                    :ARG2 (s4o1 / organization
                            :refer-number singular
                            :name (s4n2 / name
                                :op1 "Federální"
                                :op2 "rezervní"
                                :op3 "banka")
                            :place (s4h2 / human-settlement
                                :name (s4n3 / name
                                    :op1 "Kansas")))))
    :ARG2 (s4p5 / person
        :refer-number plural
        :refer-person 2nd)
    :ARG1 (s4s1 / souhlasit-001
        :aspect performance
        :modal-strength full-affirmative
            :ARG1 (s4e1 / event)
            :ARG2 (s4p3 / person)
            :ARG0 s4p4
            :manner (s4v1 / vidět-007
                :aspect state
                :modal-strength full-affirmative
                :quote s4s1
                :ARG0 s4p4
                    :ARG1 (s4z2 / zpomalit-002
                            :aspect performance
                            :modal-strength full-affirmative
                            :manner (s4j1 / jistě)
                            :ARG1 (s4t1 / thing)
                            :temporal (s4d1 / date-entity
                                :quarter 4))
                    :condition (s4p2 / podívat-se-001
                               :aspect performance
                            :modal-strength full-affirmative
                            :ARG0 s4p5
                            :ARG1 (s4d2 / date-entity
                                :quarter 3
                                :ARG0-of (s4v2 / vykazovat-001
                                        :aspect activity
                                        :modal-strength full-affirmative
                                        :ARG1 (s4r1 / růst-002
                                            :aspect activity
                                            :modal-strength full-affirmative
                                            :ARG1 s4t1
                                            :extent (s4p6 / percentage-entity
                                                :value 2.5
                                                :mod (s4z1 / zhruba)))))))))

### Example 2 (pdtsc_146_2.05-B-s1-s25, sentence 8)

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

### Example 3 (ln95046_093-B-all, sentence 3)

Sentence: Ačkoli parlamentní orgán pro kontrolu Bezpečnostní informační služby před týdnem ukončil vyšetřování podnětů ODA vůči kontrarozvědce a konstatoval , že BIS neporušila zákon , šetření de facto pokračuje dál .

(s3p4 / pokračovat-004
    :aspect activity
    :modal-strength full-affirmative
    :clausal-marker (s3d1 / de_facto)
    :duration (s3d2 / dále)
        :ARG1 (s3s2 / šetřit-003
            :modal-strength full-affirmative
            :aspect activity
            :ARG1 (s3o3 / organization
                :name (s3n3 / name
                    :op1 "Bezpečnostní"
                    :op2 "informační"
                    :op3 "služba")
                :refer-number singular)
            :ARG0 (s3o1 / orgán
                :refer-number singular
                :part (s3o2 / organization
                    :name (s3n1 / name
                        :op1 "parlament"))
                :purpose (s3k1 / kontrolovat-001
                    :aspect activity
                    :modal-strength full-affirmative
                        :ARG0 s3o1
                        :ARG1 s3o3)))
        :concession (s3a1 / and
            :op1 (s3u1 / ukončit-001
                :aspect performance
                :modal-strength full-affirmative
                :temporal (s3b4 / before
                    :op1 (s3t2 / týden))
        :ARG0 s3o1
                :ARG1 (s3v1 / vyšetřovat-001
                    :aspect activity
                    :modal-strength full-affirmative
                    :ARG0 s3o1
                    :ARG1 (s3p2 / podnět
                        :source (s3p5 / political-organization
                            :name (s3n2 / name
                                :op1 "ODA")
                            :refer-number singular)
                        :regard (s3k2 / kontrarozvědka
                            :refer-number singular)
                        :refer-number plural)))
            :op2 (s3k3 / konstatovat-002
                :ARG0 s3o1
                :ARG1 (s3p3 / porušit-001
                    :ARG0 s3o3
                    :ARG1 (s3z1 / zákon
                        :refer-number singular)
                    :aspect performance
                    :polarity -
                    :modal-strength full-negative
                    :quote s3k3)
                :modal-strength full-affirmative
                :aspect performance)))

Document-level relations among its own nodes: (s3v1 :same-event s3s2) (s3o3 :same-entity s3k2)

### Example 4 (pdtsc_093_3.02-A-s1-s25, sentence 8)

Sentence: Byla to vaše první motorka ?

(s8s1 / say-91
        :aspect activity
        :modal-strength full-affirmative
:ARG0 (s8e1 / person
              :refer-number singular
              :refer-person 1st)
:ARG2 (s8e2 / person
              :refer-number singular
              :refer-person 2nd)
:ARG1 (s8b1 / have-ord-91
        :aspect state
        :modal-strength neutral-affirmative
        :polarity umr-unknown
        :mode interoggative
        :quote s8s1
        :ARG1 (s8m1 / motorka
                     :refer-number singular
                     :ARG1-of (s8b2 / belong-91
                                      :aspect state
                                      :modal-strength full-affirmative
                                      :ARG2 s8e1))
        :ARG2 (s8p1 / ordinal-entity :value 1)))

### Example 5 (wsj0013.cz-A-all, sentence 12)

Sentence: byl to prostě další z rizikových faktorů " , které vedly naši společnost k rozhodnutí stáhnout se z nabídkového řízení , dodal .

(s12d1 / dodat-005
         :aspect performance
         :modal-strength full-affirmative
         :ARG0 (s12e1 / person
                       :refer-number singular
                       :refer-person 3rd)
         :ARG1 (s12b1 / have-role-91
                        :aspect state
                        :modal-strength full-affirmative
                        :quote s12d1
                        :ARG1 (s12t1 / event
                                       :refer-number singular)
                        :clausal-marker (s12p1 / prostě)
                        :ARG2 (s12f1 / faktor
                                       :refer-number singular
                                       :mod (s12d2 / další)
                                       :source (s12f2 / faktor
                                                        :refer-number plural
                                                        :mod (s12r1 / rizikový)
                                                        :ARG0-of (s12v1 / vést-001
                                                                          :aspect performance
                                                                          :modal-strength full-affirmative
                                                                          :ARG1 (s12s1 / společnost
                                                                                         :refer-number plural)
                                                                          :ARG2 (s12r2 / thing
                                                                                         :refer-number singular
                                                                                         :result-of (s12r4 / rozhodnout-002
                                                                                                           :aspect performance
                                                                                                           :modal-strength full-affirmative
                                                                                                           :ARG0 s12s1
                                                                                                           :ARG1 (s12s2 / stáhnout-se-001
                                                                                                                          :aspect performance
                                                                                                                          :modal-strength full-affirmative
                                                                                                                          :ARG0 s12s1
                                                                                                                          :start (s12r3 / řízení
                                                                                                                                          :refer-number singular
                                                                                                                                          :aspect process
                                                                                                                                          :modal-strength full-affirmative
                                                                                                                                          :mod (s12n1 / nabídkový))))))))))

### Example 6 (pdtsc_146_2.05-B-s1-s25, sentence 21)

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

### Example 7 (pdtsc_093_3.02-A-s1-s25, sentence 15)

Sentence: Zleva je Vlásek , to je vedoucí celého skautu , pak je tam sestra a Pepík .

(s15s1 / say-91
        :aspect activity
        :modal-strength full-affirmative
:ARG0 (s15e1 / person
              :refer-number singular
              :refer-person 1st)
:ARG2 (s15e2 / person
              :refer-number singular
              :refer-person 2nd)
:ARG1 (s15a1 / and
        :op1 (s15b1 / have-place-91
                      :aspect state
                      :modal-strength full-affirmative
                      :quote s15s1
                      :ARG1 (s15v1 / person
                                     :refer-number singular
                                     :name (s15n1 / name :op1 "Vlásek"))
                      :ARG2 (s15z1 / zleva)
                      :parenthesis (s15b2 / have-org-role-91
                                            :aspect state
                                            :modal-strength full-affirmative
                                            :ARG1 s15v1
                                            :ARG3 (s15v2 / vedoucí)
                                            :ARG2 (s15s2 / skaut
                                                           :mod (s15c1 / celý))))
        :op2 (s15b3 / have-place-91
                      :aspect state
                      :modal-strength full-affirmative
                      :quote s15s1
                      :clausal-marker (s15p1 / pak)
                      :ARG2 (s15t2 / place)
                      :ARG1 (s15a2 / and
                                     :op1 (s15s3 / person
                                                   :refer-number singular
                                                   :ARG2-of (s15h1 / have-rel-role-92
                                                                     :aspect state
                                                                     :modal-strength full-affirmative
                                                                     :ARG1 s15e1
                                                                     :ARG4 (s15s4 / sestra)))
                                      :op2 (s15p2 / person
                                                    :refer-number singular
                                                    :name (s15n2 / name :op1 "Pepík"))))))

### Example 8 (wsj0072.cz-B-s1-s10, sentence 7)

Sentence: Představitelé Bushovy administrativy se spoléhají na to , že Federální rezervní banka sníží sazby a finanční trhy také zřejmě očekávají snazší přístup k úvěrům .

(s7a1 / and
        :op1 (s7s1 / spoléhat-se-001
            :aspect activity
            :modal-strength full-affirmative
            :ARG0 (s7p4 / person
                :refer-number plural
                :ARG0-of (s7p1 / představovat-003
                    :aspect state
                    :modal-strength full-affirmative
                    :ARG1 (s7a2 / administrativa
                            :possessor (s7p3 / person
                                :name (s7n1 / name
                                    :op1 "Bush")
                                :refer-number singular)
                            :refer-number singular)))
            :ARG1 (s7s2 / snížit-001
                :aspect performance
                :modal-strength full-affirmative
                :ARG0 (s7o2 / organization
                    :refer-number singular
                    :name (s7n2 / name
                        :op1 "Federální"
                        :op2 "rezervní"
                        :op3 "banka"))
                :ARG1 (s7s3 / sazba
                    :refer-number plural)))
        :op2 (s7o1 / očekávat-001
            :aspect activity
            :modal-strength partial-affirmative
            :ARG0 (s7t1 / trh
                :mod (s7f2 / finanční)
                :refer-number plural)
            :clausal-marker (s7t2 / také)
            :clausal-marker (s7z1 / zřejmě)
            :ARG1 (s7p2 / přístup
                :mod (s7s4 / snazší)
                :goal (s7u1 / úvěr
                    :refer-number plural)
                :refer-number singular)))

### Example 9 (ln95046_093-B-all, sentence 10)

Sentence: Členové komise si včera rozdělili úkoly na příští dny a k dalšímu jednání se sejdou 8 . března .

(s10a1 / and
        :op1 (s10r1 / rozdělit-002
            :modal-strength full-affirmative
            :aspect performance
            :ARG0 (s10p2 / person
                :refer-number plural
                :ARG1-of (s10h1 / have-org-role-91
                   :aspect state
                    :modal-strength full-affirmative
                    :ARG3 (s10c1 / člen
                        :refer-number plural)
                    :ARG2 (s10k1 / komise
                            :refer-number singular)))
            :temporal (s10v1 / včera)
            :ARG2 s10p2
            :ARG1 (s10u1 / úkol
                :temporal (s10d1 / den
                    :mod (s10p1 / příští)
                    :refer-number plural)
                :refer-number plural))
        :op2 (s10s1 / sejít-se-001
            :aspect performance
            :modal-strength full-affirmative
            :ARG0 s10p2
            :ARG1 s10p2
            :purpose (s10j1 / jednat-001
                :aspect activity
                :modal-strength full-affirmative
                :ARG0 s10p2
                :mod (s10d2 / dále))
            :temporal (s10d3 / date-entity
                :month 3
                :day 8)))

### Example 10 (wsj0072.cz-B-s1-s10, sentence 1)

Sentence: Známky zpomalující ekonomiky stupňují tlak na Federální rezervní banku , aby snížila krátkodobé úrokové míry , není však jasné , zda to centrální banka udělá .

(s1b1 / but-91
        :ARG1 (s1s1 / stupňovat-001
            :aspect activity
            :modal-strength full-affirmative
            :ARG0 (s1z1 / známka
                :mod (s1e1 / ekonomika
                    :ARG1-of (s1z2 / zpomalovat-002
                        :aspect activity
                        :modal-strength full-affirmative)
                    :refer-number singular)
                :refer-number plural)
            :ARG1 (s1t1 / tlačit-005
                :aspect activity
                :modal-strength full-affirmative
                :ARG0 s1z1
                :ARG1 (s1o1 / organization
                    :name (s1n1 / name
                        :op1 "Federální"
                        :op2 "rezervní"
                        :op3 "banka")
                    :refer-number singular)
                :ARG2 (s1s2 / snížit-001
                    :aspect activity
                    :modal-strength full-affirmative
                    :ARG0 s1o1
                    :ARG1 (s1m1 / míra
                        :duration (s1k1 / krátkodobý)
                        :mod (s1u1 / úrokový)
                    :refer-number plural))))
        :ARG2 (s1h1 / have-mod-91
            :aspect state
            :modal-strength full-negative
            :polarity -
            :ARG2 (s1j1 / jasný)
            :ARG1 (s1u2 / udělat-006
                :aspect performance
                :modal-strength neutral-affirmative
                :polarity umr-unknown
                :ARG1 s1s2
                :ARG0 (s1o2 / organization
                    :name (s1n2 / name
                        :op1 "centrální"
                        :op2 "banka")
                    :refer-number singular))))

Document-level relations among its own nodes: (s1o1 :same-entity s1o2)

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
