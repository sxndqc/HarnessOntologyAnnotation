### Example 1 (english_umr-0004, sentence 27)

Sentence: let's see is it while he's up in the ladder ?

(s27s / see-01
  :ARG0 (s27p / person
          :refer-person 1st
          :refer-number plural)
  :ARG1 (s27u / umr-choice
          :op1 (s27h / have-temporal-91
          :ARG1 (s27e / event)
          :ARG2 (s27h2 / have-place-91
              :ARG1 (s27p2 / person
                    :refer-person 3rd
                  :refer-number singular)
              :ARG2 (s27p3 / place
                  :ARG1-of (s27u2 / up-03
                        :ARG2 (s27l / ladder
                            :refer-number singular)
                      :aspect state
                      :modal-strength full-affirmative))
              :aspect state
              :modal-strength neutral-affirmative)
          :aspect state)
      :op2 (s27e2 / event))
  :mode imperative
  :aspect state)

Document-level relations among its own nodes: (root :modal author) (author :neutral-affirmative s27h2) (author :neutral-affirmative s27u2) (author :partial-affirmative s27s)

### Example 2 (english_umr-0004, sentence 120)

Sentence: one of them has a . . what do you call those little [l.l?] um paddleball?

(s120a / and
        :op1 (s120h / have-91
                :ARG1 (s120p / person
                        :refer-person 3rd
                        :quant 1
                        :ARG1-of (s120i2 / include-91
                                :ARG2 (s120p2 / person
                                        :refer-person 3rd
                                        :refer-number plural)))
                :ARG2 (s120p4 / paddleball
                        :refer-number singular
                        :ARG1-of (s120i / identity-91
                                :ARG2 s120u))
                :aspect state)
        :op2 (s120c / call-01
                :ARG0 (s120p3 / person
                        :refer-person 2nd
                        :refer-number singular)
                :ARG1 (s120t / thing
                        :refer-number plural
                        :mod (s120t2 / that)
                        :mod (s120l / little))
                :ARG2 (s120u / umr-unknown)
                :mode interrogative
                :aspect habitual))

Document-level relations among its own nodes: (s120h :overlap s120c) (root :modal author) (author :full-affirmative s120h) (s120p2 :subset-of s120p)

### Example 3 (english_umr-0004, sentence 95)

Sentence: Only they don't wipe them off first .

(s95h / have-concession-91
        :ARG1 (s95e / event)
        :ARG2 (s95w / wipe-off-03
                :ARG0 (s95p / person
                        :refer-person 3rd
                        :refer-number plural)
                :ARG2 (s95t / thing
                        :refer-person 3rd
                        :refer-number plural)
                :ord (s95b / before
                        :op1 s95e)
                :polarity -
                :aspect performance))

Document-level relations among its own nodes: (root :modal author) (author :full-negative s95w)

### Example 4 (english_umr-0004, sentence 73)

Sentence: And he kind of watches her go by .

(s73w / watch-01
  :ARG0 (s73p / person
          :refer-person 3rd
          :refer-number singular)
  :ARG1 (s73g / go-01
          :ARG1 (s73p2 / person
                  :refer-person 3rd
                  :refer-number singular)
          :direction (s73b / by)
          :aspect activity)
  :degree downtoner
  :aspect state)

Document-level relations among its own nodes: (s73w :overlap s73g) (root :modal author) (author :full-affirmative s73w) (s73p :full-affirmative s73w) (s73w :unspecified s73g) (author :full-affirmative s73p)

### Example 5 (english_umr-0004, sentence 83)

Sentence: . . and he goes . . you know {brushing gesture} and then you see three other boys about his age .

(s83a / and
  :op1 (s83g / go-05
         :ARG0 (s83p / person
                 :refer-person 3rd
                 :refer-number singular)
         :ARG1 (s83g2 / gesture-91
                :ARG0 s83p
                :ARG1 (s83b / brush-off-04))
         :aspect endeavor)
  :op2 (s83s / see-01
         :ARG0 (s83p2 / person
                 :refer-person 2nd
                 :refer-number singular)
         :ARG1 (s83b2 / boy
                 :quant 3
                 :mod (s83o / other)
                 :ARG1-of (s83h / have-age-91
                            :ARG2 (s83a2 / about
                                    :op1 (s83t / temporal-quantity
                                           :ARG2-of (s83h2 / have-age-91
                                                      :ARG1 s83p)))))
         :aspect state
         :temporal (s83t3 / then)))

Document-level relations among its own nodes: (s83g :after s83s) (root :modal author) (author :full-affirmative s83g) (author :full-affirmative s83s)

### Example 6 (english_umr-0004, sentence 107)

Sentence: and the g guy on the bike gives the other kids gives the kid that returns his hat . . three pears to share with his buddies.

(s107g / give-01
  :ARG0 (s107g2 / guy
          :refer-number singular
          :place (s107b / bike
                   :refer-number singular))
  :ARG1 (s107p / pear
          :quant 3)
  :ARG2 (s107k / kid
          :refer-number singular
          :ARG0-of (s107r / return-02
                     :ARG1 (s107h2 / hat
                             :refer-number singular
                             :possessor s107g2)
                     :ARG2 s107g2
                     :aspect performance))
  :purpose (s107s / share-01
             :ARG0 s107k
             :ARG1 s107p
             :ARG2 (s107p2 / person
                     :ARG1-of (s107h3 / have-rel-role-92
                                :ARG2 s107k
                                :ARG3 (s107b2 / buddy))
                     :refer-number plural)
             :aspect performance)
  :aspect performance)

Document-level relations among its own nodes: (s107g :before s107r) (s107g :after s107s) (root :modal author) (author :full-affirmative s107r) (author :full-affirmative s107s) (author :full-affirmative s107g)

### Example 7 (english_umr-0004, sentence 123)

Sentence: . . chong chong chong chong .

(s123e / emit-sound-91
        :ARG1 (s123t / thing)
        :ARG2 (s123a / and
                :op1 (s123s / string-entity :value "chong")
                :op2 (s123s2 / string-entity :value "chong")
                :op3 (s123s3 / string-entity :value "chong")
                :op4 (s123s4 / string-entity :value "chong")))

### Example 8 (english_umr-0004, sentence 13)

Sentence: But I don't think you see the apron at first .

(s13h / have-concession-91
  :ARG1 (s13e / event)
  :ARG2 (s13t / think-01
          :ARG0 (s13p / person
                  :refer-person 1st
                  :refer-number singular)
          :ARG1 (s13s / see-01
                  :ARG0 (s13p2 / person
                          :refer-person 2nd
                          :refer-number singular)
                  :ARG1 (s13a / apron
                          :refer-number singular)
                  :temporal (s13a2 / at-first)
                :polarity -
                  :aspect state
          :modal-predicate s13t))
      :aspect state
      :modal-strength full-affirmative)

Document-level relations among its own nodes: (s13a2 :contained s13s) (root :modal author) (author :neutral-negative s13s)

### Example 9 (english_umr-0004, sentence 141)

Sentence: . . throughout the whole thing.

(s141h / have-duration-91
        :ARG1 (s141e / event)
        :ARG2 (s141t5 / thing
                 :extent (s141w2 / whole)
                 :refer-number singular))

### Example 10 (english_umr-0004, sentence 116)

Sentence: one of the pears . . flies out .

(s116f / fly-01
        :ARG2 (s116p / pear
                :quant 1
                :ARG2-of (s116i2 / include-91
                        :ARG1 (s116p2 / pear
                                :refer-number plural)))
        :direction (s116o / out)
        :source (s116t2 / thing)
        :cause (s116e / event)
        :aspect performance)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s116f)

### A passage with its document-level relations (english_umr-0004, sentences 1-5)

Input:

1	Okay .
2	U—m the s the scene opens up with um you see a tree ,
3	k kay ?
4	And there's a ladder coming out . . o of the tree ,
5	and there's a man at the top of the ladder ,

Answer:

# ::snt 1
# sentence level graph:
(s1o / okay-04)

# ::snt 2
# sentence level graph:
(s2o2 / open-02
  :ARG1 (s2s3 / scene
          :refer-number singular)
  :manner (s2s4 / see-01
            :ARG0 (s2p2 / person
                    :refer-person 2nd
                    :refer-number singular)
            :ARG1 (s2t2 / tree
                    :refer-number singular)
            :aspect state)
  :aspect performance)

# ::snt 3
# sentence level graph:
(s3o / okay-04
  :aspect state
  :ARG2-of (s3r / request-confirmation-91
             :ARG1 (s3e / event)))

# ::snt 4
# sentence level graph:
(s4e / exist-91
  :ARG1 (s4c / come-33
          :ARG1 s4l
          :ARG3 (s4t / tree
                  :refer-number singular)
          :aspect state)
  :ARG2 (s4l / ladder
          :refer-number singular)
  :aspect state)

# ::snt 5
# sentence level graph:
(s5h / have-place-91
  :ARG1 (s5m / man
          :refer-number singular)
  :ARG2 (s5t / top
          :part-of (s5l / ladder
                     :refer-number singular)
          :refer-number singular)
  :aspect state)

# document level relations:
(d / document
    :temporal ((present-reference :overlap s2o2)
        (s2o2 :overlap s2s4)
        (s2o2 :overlap s3o)
        (s2s4 :overlap s4e)
        (s4e :overlap s5h))
    :modal ((root :modal author)
        (author :full-affirmative s2s4)
        (author :full-affirmative s2o2)
        (author :neutral-affirmative s3o)
        (author :full-affirmative s4e)
        (author :full-affirmative s5h))
    :coref ((s2o2 :same-event s3e)
        (s2t2 :same-entity s4t)
        (s4l :same-entity s5l)))
