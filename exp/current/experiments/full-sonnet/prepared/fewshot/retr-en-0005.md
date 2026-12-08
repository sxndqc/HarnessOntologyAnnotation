### Example 1 (english_umr-0002, sentence 1)

Sentence: Lindsay left in order to eat lunch .

(s1l / leave-02
    :ARG0 (s1p / person
        :name (s1n / name :op1 "Lindsay"))
    :aspect performance
    :purpose (s1e / eat-01
        :ARG0 s1p
        :ARG1 (s1l2 / lunch)
        :aspect performance))

Document-level relations among its own nodes: (document-creation-time :before s1l) (s1l :after s1e) (root :modal author) (author :full-affirmative s1l) (author :full-negative s1e)

### Example 2 (english_umr-0004, sentence 133)

Sentence: And the other full basket is gone .

(s133g / gone-02
        :ARG1 (s133b / basket
                :refer-number singular
                :ARG1-of (s133o / other-01)
                :ARG1-of (s133f / full-09))
        :aspect state)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s133g)

### Example 3 (english_umr-0004, sentence 27)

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

### Example 4 (english_umr-0004, sentence 99)

Sentence: and one kid takes the rock that he tripped on and he throws it off to the side of the roa—d ,

(s99a / and
  :op1 (s99t / take-01
         :ARG0 (s99k / kid
                 :quant 1)
         :ARG1 (s99r / rock
                 :refer-number singular
                 :ARG1-of (s99t2 / trip-04
                            :ARG0 (s99p / person
                                    :refer-person 3rd
                                    :refer-number singular)
                            :aspect performance))
         :aspect performance)
  :op2 (s99t3 / throw-01
         :ARG0 s99k
         :ARG1 s99r
         :ARG2 (s99s / side
                 :refer-number singular
                 :part-of (s99r2 / road
                         :refer-number singular))
         :direction (s99o / off)
         :aspect performance))

Document-level relations among its own nodes: (s99t :after s99t3) (s99t :before s99t2) (root :modal author) (author :full-affirmative s99t2) (author :full-affirmative s99t) (author :full-affirmative s99t3)

### Example 5 (english_umr-0004, sentence 87)

Sentence: I don't know .

(s87k / know-01
  :ARG0 (s87p / person
          :refer-person 1st
          :refer-number singular)
  :ARG1 (s87t / thing)
  :polarity -
  :aspect state)

Document-level relations among its own nodes: (root :modal author) (author :full-negative s87k)

### Example 6 (english_umr-0004, sentence 106)

Sentence: and then he brings his hat to him ,

(s106b / bring-01
  :ARG0 (s106p / person
          :refer-person 3rd
          :refer-number singular)
  :ARG1 (s106h / hat
          :refer-number singular
          :possessor (s106p2 / person
                  :refer-person 3rd
                  :refer-number singular))
  :ARG2 s106p2
  :temporal (s106t / then)
  :aspect performance)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s106b)

### Example 7 (english_umr-0004, sentence 37)

Sentence: And he's up there in the tree .

(s37h / have-place-91
  :ARG1 (s37p / person
          :refer-person 3rd
          :refer-number singular)
  :ARG2 (s37t2 / there
      :ARG1-of (s37u / up-03
              :ARG2 (s37t / tree
                      :refer-number singular)))
  :aspect state)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s37h)

### Example 8 (english_umr-0004, sentence 43)

Sentence: I'm giving you all these details .

(s43g / give-01
  :ARG0 (s43p / person
          :refer-person 1st
          :refer-number singular)
  :ARG1 (s43d / detail
          :quant (s43a / all)
          :mod (s43t / this)
          :refer-number plural)
  :ARG2 (s43p2 / person
          :refer-person 2nd
          :refer-number singular)
  :aspect activity)

Document-level relations among its own nodes: (present-reference :overlap s43g) (root :modal author) (author :full-affirmative s43g)

### Example 9 (english_umr-0004, sentence 45)

Sentence: U—m the . . the reason I'm giving you the details is cause I don't know what the point of the movie was.

(s45h / have-reason-91
  :ARG1 (s45g / give-01
          :ARG0 (s45p / person
                  :refer-person 1st
                  :refer-number singular)
          :ARG1 (s45d / detail
                  :refer-number plural)
          :ARG2 (s45p2 / person
                  :refer-person 2nd
                  :refer-number singular)
          :aspect activity)
  :ARG2 (s45k / know-01
          :ARG0 s45p
          :ARG1 (s45p3 / point
          :refer-number singular
          :purpose-of (s45m / movie
              :refer-number singular))
      :polarity -
          :aspect state))

Document-level relations among its own nodes: (s45g :overlap s45h) (s45h :overlap s45k) (root :modal author) (author :full-affirmative s45g) (s45g :full-affirmative s45k) (author :full-negative s45g) (author :full-affirmative s45g)

### Example 10 (english_umr-0004, sentence 7)

Sentence: A-nd then . . it shifts

(s7s / shift-01
  :ARG1 (s7t / thing
          :refer-person 3rd
          :refer-number singular)
  :temporal (s7t2 / then)
  :aspect performance)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s7s)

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
