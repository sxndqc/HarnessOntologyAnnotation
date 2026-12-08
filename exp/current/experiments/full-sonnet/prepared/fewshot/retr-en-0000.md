### Example 1 (english_umr-0004, sentence 23)

Sentence: That's why it fell off in the first place .

(s23h / have-reason-91
  :ARG1 (s23f / fall-01
          :ARG1 (s23t / thing
          :refer-person 3rd
                  :refer-number singular)
          :direction (s23o / off)
          :aspect performance)
  :ARG2 (s23e / event
      :mod (s23t2 / that))
  :mod (s23i2 / in-the-first-place)
  :aspect state)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s23f) (author :full-affirmative s23h)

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

### Example 3 (english_umr-0004, sentence 133)

Sentence: And the other full basket is gone .

(s133g / gone-02
        :ARG1 (s133b / basket
                :refer-number singular
                :ARG1-of (s133o / other-01)
                :ARG1-of (s133f / full-09))
        :aspect state)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s133g)

### Example 4 (english_umr-0004, sentence 22)

Sentence: and places it in in the basket which is very full .

(s22p / place-01
  :ARG0 (s22p2 / person)
  :ARG1 (s22t / thing
      :refer-person 3rd
          :refer-number singular)
  :ARG2 (s22b / basket
          :refer-number singular
          :ARG1-of (s22f / full
          :ARG2 (s22t2 / thing)
                  :degree (s22v / very))
                  :aspect state)
  :aspect performance)

Document-level relations among its own nodes: (s22p :overlap s22f) (root :modal author) (author :full-affirmative s22f) (author :full-affirmative s22p)

### Example 5 (english_umr-0004, sentence 42)

Sentence: A--nd . . u--m the bicycle's way too big for the kid .

(s42h / have-degree-92
  :ARG1 (s42b / bicycle
          :refer-number singular)
  :ARG2 (s42b2 / big)
  :ARG3 (s42t / too
          :degree intensifier)
  :ARG6 (s42k / kid
          :refer-number singular)
  :aspect state)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s42h)

### Example 6 (english_umr-0004, sentence 37)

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

### Example 7 (english_umr-0004, sentence 9)

Sentence: plucking a pear from the tree .

(s9p / pluck-01
  :ARG0 (s9p2 / person)
  :ARG1 (s9p3 / pear
          :refer-number singular)
  :ARG2 (s9t / tree
          :refer-number singular)
  :aspect activity
  :modal-strength full-affirmative)

### Example 8 (english_umr-0004, sentence 114)

Sentence: One of the pears ,

(s114p / pear
        :quant 1
        :ARG1-of (s114i2 / include-91
                :ARG2 (s114p2 / pear
                        :refer-number plural)))

### Example 9 (english_umr-0004, sentence 97)

Sentence: . . and pour them in .

(s97a / and
        :op1 (s97e / event)
        :op2 (s97p / pour-01
                :ARG0 (s97p2 / person)
                :ARG1 (s97t / thing
                        :refer-person 3rd
                        :refer-number plural)
                :ARG3 (s97t2 / thing)
                :aspect performance))

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s97p)

### Example 10 (english_umr-0004, sentence 68)

Sentence: like at a at a distance ,

(s68h / have-manner-91
        :ARG1 (s68e / event)
        :ARG2 (s68d / distant-01
                :ARG1 (s68p / person)
                :aspect state
                :modal-strength full-affirmative))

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
