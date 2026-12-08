### Example 1 (english_umr-0004, sentence 94)

Sentence: they . . u--m . . help him . . put the pears back in the basket.

(s94h / help-01
  :ARG0 (s94p / person
          :refer-person 3rd
          :refer-number plural)
  :ARG1 (s94p2 / put-01
          :ARG0 (s94p3 / person
                  :refer-person 3rd
                  :refer-number singular)
          :ARG1 (s94p4 / pear
                  :refer-number plural)
          :ARG2 (s94b / basket
                  :refer-number singular)
          :mod (s94b2 / back)
          :aspect performance)
  :ARG2 s94p3
  :aspect performance)

Document-level relations among its own nodes: (s94h :overlap s94p2) (root :modal author) (author :full-affirmative s94p2) (author :full-affirmative s94h)

### Example 2 (english_umr-0004, sentence 113)

Sentence: Before he meets the girl ?

(s113h / have-temporal-91
        :ARG1 (s113e / event)
        :ARG2 (s113b / before
                :op1 (s113m / meet-03
                        :ARG0 (s113p / person
                                :refer-person 3rd
                                :refer-number singular)
                        :ARG1 (s113g / girl
                                :refer-number singular)
                        :aspect performance)))

Document-level relations among its own nodes: (s113m :before s113e) (root :modal author) (author :full-affirmative s113m)

### Example 3 (english_umr-0004, sentence 75)

Sentence: he when he turns around his hat flies off .

(s75f / fly-01
  :ARG2 (s75h / hat
          :refer-number singular
          :possessor (s75p / person
                  :refer-person 3rd
                  :refer-number singular))
  :direction (s75o / off)
  :temporal (s75t / turn-01
              :ARG0 s75p
              :ARG1 s75p
              :direction (s75a / around)
              :aspect performance)
  :aspect performance)

Document-level relations among its own nodes: (s75f :overlap s75t) (root :modal author) (author :full-affirmative s75t) (author :full-affirmative s75f)

### Example 4 (english_umr-0004, sentence 127)

Sentence: Then they walk by-- the man who was picking the pears .

(s127w / walk-01
  :ARG0 (s127p / person
          :refer-person 3rd
          :refer-number plural)
  :ARG2 (s127b / by
        :op1 (s127m / man
                :refer-number singular
                :ARG0-of (s127p2 / pick-01
                        :ARG1 (s127p3 / pear
                                :refer-number plural)
                        :aspect activity)))
  :temporal (s127t / then)
  :aspect endeavor)

Document-level relations among its own nodes: (s127w :before s127p2) (root :modal author) (author :full-affirmative s127p2) (author :full-affirmative s127w)

### Example 5 (english_umr-0004, sentence 9)

Sentence: plucking a pear from the tree .

(s9p / pluck-01
  :ARG0 (s9p2 / person)
  :ARG1 (s9p3 / pear
          :refer-number singular)
  :ARG2 (s9t / tree
          :refer-number singular)
  :aspect activity
  :modal-strength full-affirmative)

### Example 6 (english_umr-0004, sentence 52)

Sentence: u--m the movie was in color .

(s52h / have-mod-91
  :ARG1 (s52m2 / movie
          :refer-number singular)
  :ARG2 (s52c2 / color)
  :aspect state)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s52h)

### Example 7 (english_umr-0004, sentence 42)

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

### Example 8 (english_umr-0004, sentence 23)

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

### Example 9 (english_umr-0004, sentence 50)

Sentence: . . he stops ,

(s50s / stop-01
  :ARG1 (s50p / person
          :refer-person 3rd
          :refer-number singular)
  :aspect performance)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s50s)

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
