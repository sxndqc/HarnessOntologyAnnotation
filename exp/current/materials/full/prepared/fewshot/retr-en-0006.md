### Example 1 (english_umr-0004, sentence 52)

Sentence: u--m the movie was in color .

(s52h / have-mod-91
  :ARG1 (s52m2 / movie
          :refer-number singular)
  :ARG2 (s52c2 / color)
  :aspect state)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s52h)

### Example 2 (english_umr-0004, sentence 37)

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

### Example 3 (english_umr-0004, sentence 9)

Sentence: plucking a pear from the tree .

(s9p / pluck-01
  :ARG0 (s9p2 / person)
  :ARG1 (s9p3 / pear
          :refer-number singular)
  :ARG2 (s9t / tree
          :refer-number singular)
  :aspect activity
  :modal-strength full-affirmative)

### Example 4 (english_umr-0004, sentence 104)

Sentence: And so one of them whistles .

(s104w / whistle-01
        :ARG0 (s104p / person
                :refer-person 3rd
                :quant 1
                :ARG1-of (s104i / include-91
                        :ARG2 (s104p2 / person
                                :refer-person 3rd
                                :refer-number plural)))
        :reason (s104e / event)
        :aspect endeavor)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s104w)

### Example 5 (english_umr-0004, sentence 135)

Sentence: And he sees the kids walking by and eating their pears .

(s135s / see-01
  :ARG0 (s135p / person
          :refer-person 3rd
          :refer-number singular)
  :ARG1 (s135a / and
          :op1 (s135w / walk-01
                 :ARG0 (s135k / kid
                         :refer-number plural)
                 :direction (s135b / by)
                 :aspect activity)
          :op2 (s135e / eat-01
                 :ARG0 s135k
                 :ARG1 (s135p2 / pear
                         :refer-number plural
                         :possessor s135k)
                 :aspect activity))
  :aspect state)

Document-level relations among its own nodes: (s135w :overlap s135e) (root :modal author) (author :full-affirmative s135s) (s135p :full-affirmative s135s) (s135s :unspecified s135e) (author :full-affirmative s135p)

### Example 6 (english_umr-0004, sentence 36)

Sentence: ? and then then you're back to the man in the tree .

(s36h / have-place-91
  :ARG1 (s36p / person
          :refer-person 2nd
          :refer-number singular)
  :ARG2 (s36m / man
          :place (s36t / tree
                :refer-number singular))
  :mod (s36b / back)
  :temporal (s36t2 / then)
  :aspect state)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s36h)

### Example 7 (english_umr-0004, sentence 70)

Sentence: And he's riding on a lane ,

(s70r / ride-01
  :ARG0 (s70p / person
          :refer-person 3rd
          :refer-number singular)
  :path (s70l / lane
          :refer-number singular)
  :aspect activity)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s70r)

### Example 8 (english_umr-0004, sentence 140)

Sentence: . . used ,

(s140u / use-01
         :ARG1 (s140t / thing)
         :aspect process
         :modal-strength full-negative)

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

### Example 10 (english_umr-0004, sentence 60)

Sentence: so u--m the kid on the bicycle ,

(s60k / kid
  :refer-number singular
  :place (s60b / bicycle
        :refer-number singular))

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
