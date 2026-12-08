### Example 1 (ln95046_093-B-all, sentence 10)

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

### Example 2 (ln94210_111-A-all, sentence 8)

Sentence: Přestože oznamované zvýšení znamená měsíčně jen průměrně o 21.70 Kč vyšší vydání , víme , že pro některé čtenáře může být předplatné v čtvrtletním nebo ročním součtu tak vysoké , že mohou zvažovat i zrušení odběru novin .

(s8s / say-91
        :aspect activity
        :modal-strength full-affirmative
:ARG1 (s8v1 / vědět-001
        :aspect state
        :modal-strength full-affirmative
        :quote s8s
        :concession (s8z1 / znamenat-001
                            :aspect state
                            :modal-strength full-affirmative
                            :ARG1 (s8z2 / zvýšit-001
                                          :aspect performance
                                          :modal-strength full-affirmative
                                          :ARG0 (s8e3 / person
                                                        :refer-number plural
                                                        :refer-person 1st)
                                          :ARG1 (s8c0 / cena
                                                        :refer-number singular)
                                                        :ARG1-of (s8o1 / oznámit-001
                                                                         :aspect performance
                                                                         :modal-strength full-affirmative
                                                                         :ARG0 s8e3
                                                                         :ARG2 (s8e2 / person
                                                                                      :refer-number plural)))
                            :ARG2 (s8v2 / vydat-10
                                          :aspect habitual
                                          :modal-strength neutral-affirmative
                                          :clausal-marker (s8j1 / jen)
                                          :frequency (s8m1 / měsíčně)
                                          :extent (s8p1 / průměrně)
                                          :ARG0 s8e2
                                          :ARG1 (s8c3 / částka
                                                        :refer-number singular
                                                        :ARG1-of (s8h1 / have-quant-91
                                                                         :aspect state
                                                                         :modal-strength full-affirmative
                                                                         :ARG2 (s8v5 / volume-quantity)
                                                                         :ARG3 (s8v3 / vysoký
                                                                         :degree (s8m2 / more)
                                                                         :extent (s8m3 / monetary-quantity
                                                                                     :quant 21.70
                                                                                     :unit (s8k1 / koruna)))))))
       :ARG0 s8e3
       :ARG1 (s8b1 / have-mod-91
                     :aspect state
                     :modal-strength neutral-affirmative
                     :affectee (s8c1 / person
                                       :refer-number plural
                                       :ARG0-of (s8c4 / číst-002
                                                        :aspect habitual
                                                        :modal-strength full-affirmative)
                                       :mod (s8n1 / některý))
                     :ARG1 (s8p2 / předplatné
                                   :quant (s8s1 / součet
                                                  :mod (s8o2 / or
                                                               :op1 (s8c2 / čtvrtletní)
                                                               :op2 (s8r1 / roční))))
                     :ARG2 (s8v4 / vysoký
                               :extent (s8t1 / tak
                                               :result (s8z3 / zvažovat-002
                                                               :aspect activity
                                                               :modal-strength neutral-affirmative
                                                               :clausal-marker (s8i1 / i)
                                                               :ARG0 s8c1
                                                               :ARG1 (s8z4 / zrušit-001
                                                                             :aspect performance
                                                                             :modal-strength neutral-affirmative
                                                                             :ARG0 s8c1
                                                                             :ARG1 (s8o3 / odebírat-003
                                                                                           :aspect habitual
                                                                                           :modal-strength full-affirmative
                                                                                           :ARG0 s8c1
                                                                                           :ARG1 (s8n2 / noviny
                                                                                                         :refer-number singular)))))))))

Document-level relations among its own nodes: (s8e2 :subset-of s8c1)

### Example 3 (pdtsc_146_2.05-B-s1-s25, sentence 9)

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

### Example 5 (ln95046_093-B-all, sentence 8)

Sentence: Pozván bude i bývalý pracovník BIS Michal Čelechovský , který o to sám požádal .

(s8p1 / pozvat-001
    :aspect performance
    :modal-strength full-affirmative
        :clausal-marker (s8i1 / i)
        :ARG1 (s8p4 / person
            :refer-number singular
            :name (s8n1 / name
                :op1 "Michal"
                :op2 "Čelechovský")
            :ARG1-of (s8h1 / have-org-role-91
                :modal-strength full-affirmative
                :aspect state
                :ARG2 (s8o1 / organization
                            :name (s8n2 / name
                                :op1 "BIS")
                            :refer-number singular)
                :ARG3 (s8p2 / předseda
                    :mod (s8b2 / bývalý)
                    :refer-number singular))
        :ARG1-of (s8p3 / požádat-001
            :aspect performance
            :modal-strength full-affirmative
                :manner (s8s1 / sám
                    :refer-number singular)
                :ARG0 s8p4)))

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

### Example 7 (ln94210_111-A-all, sentence 7)

Sentence: Víme , že každé zvýšení ceny je nepopulární , a tak doufáme , že s touto cenou vydržíme opět alespoň rok , zatímco ceny ostatních novin se budou v dalších čtvrtletích zvyšovat .

(s7s1 / say-91
        :aspect activity
        :modal-strength full-affirmative
:ARG1 (s7c / consecutive
        :op1 (s7v1 / vědět-001
                      :aspect state
                      :modal-strength full-affirmative
                      :quote s7s1
                      :ARG0 (s7p / person
                                  :refer-number plural
                                  :refer-person 1st)
                      :ARG1  (s7b1 / have-mod-91
                                          :aspect state
                                          :modal-strength full-affirmative
                                          :ARG1 (s7z1 / zvýšit-001
                                                        :aspect performance
                                                        :modal-strength full-affirmative
                                                        :ARG1 (s7c1 / cena
                                                                 :refer-number singular)
                                                                 :quant (s7k1 / každý))
                                          :ARG2 (s7p1 / populární
                                                        :polarity -)))
         :clausal-marker (s7t1 / tak)
         :op2 (s7d1 / doufat-001
                       :aspect activity
                       :modal-strength full-affirmative
                       :quote s7s1
                       :ARG0 s7p
                       :ARG1 (s7v2 / vydržet-002
                                     :aspect state
                                     :modal-strength full-affirmative
                                     :ARG0 s7p
                                     :ARG1 (s7c2 / cena
                                                   :refer-number singular
                                                   :mod (s7t2 / tento))
                                     :mod (s7o1 / opět)
                                     :duration (s7r1 / rok
                                                       :refer-number singular
                                                       :clausal-marker (s7a1 / alespoň))
                                                       :condition (s7z2 / zvyšovat-001
                                                       :aspect activity
                                                       :modal-strength full-affirmative
                                                       :ARG1 (s7c3 / cena
                                                                     :refer-number singular
                                                                     :part (s7n1 / noviny
                                                                                    :refer-number singular
                                                                                    :mod (s7o2 / ostatní)))
                                                       :temporal (s7c4 / čtvrtletí
                                                                          :refer-number plural
                                                                          :mod (s7d2 / další )))))))

### Example 8 (pdtsc_146_2.05-B-s1-s25, sentence 13)

Sentence: Je už po smrti .

(s13s1 / say-91
    :aspect state
        :modal-strength full-affirmative
        :ARG0 (s13p1 / person
            :refer-number singular
        :refer-person 1st)
    :ARG2 (s13p2 / person
        :refer-number singular
        :refer-person 2nd)
    :ARG1 (s13z1 / zemřít-001
        :aspect performance
            :modal-strength full-affirmative
            :quote s13s1
        :ARG1 (s13p3 / person
                    :refer-number singular)
            :temporal (s13u1 / už)))

### Example 9 (pdtsc_093_3.02-A-s1-s25, sentence 19)

Sentence: Pepík je tam .

(s19s1 / say-91
        :aspect activity
        :modal-strength full-affirmative
:ARG0 (s19e1 / person
              :refer-number singular
              :refer-person 1st)
:ARG2 (s19e2 / person
              :refer-number singular
              :refer-person 2nd)
:ARG1 (s19b1 / have-place-91
              :aspect state
              :modal-strength full-affirmative
              :quote s19s1
              :ARG1 (s19p1 / person
                             :refer-number singular
                             :name (s19n2 / name :op1 "Pepík"))
              :ARG2 (s19t1 / place)))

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
