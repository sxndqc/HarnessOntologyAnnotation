### Example 1 (english_umr-0004, sentence 65)

Sentence: And he rides off .

(s65r / ride-01
  :ARG0 (s65p / person
          :refer-person 3rd
          :refer-number singular)
  :direction (s65o / off)
  :aspect endeavor)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s65r)

### Example 2 (english_umr-0004, sentence 17)

Sentence: and the basket's full ,

(s17f / full-09
  :ARG1 (s17b / basket
          :refer-number singular)
  :ARG2 (s17t / thing)
  :aspect state)

Document-level relations among its own nodes: (root :modal author)

### Example 3 (english_umr-0004, sentence 8)

Sentence: and you see him ,

(s8s / see-01
  :ARG0 (s8p / person
          :refer-person 2nd
          :refer-number singular)
  :ARG1 (s8e / event
          :ARG0 (s8p2 / person
                  :refer-person 3rd
                  :refer-number singular))
  :aspect state)

Document-level relations among its own nodes: (s8s :overlap s8e) (root :modal author) (author :full-affirmative s8s) (s8p :full-affirmative s8s) (s8s :unspecified s8e) (author :full-affirmative s8p)

### Example 4 (english_umr-0004, sentence 67)

Sentence: riding off and the next scene you see him ,

(s67a / and
  :op1 (s67r / ride-01
        :ARG0 s67p
        :direction (s67o / off)
        :aspect activity)
  :op2 (s67s / see-01
        :ARG0 (s67p2 / person
                :refer-person 2nd
                :refer-number singular)
        :ARG1 (s67p / person
                :refer-person 3rd
                :refer-number singular)
        :temporal (s67s2 / scene
                :mod (s67n / next))
        :aspect state))

Document-level relations among its own nodes: (s67r :after s67s) (root :modal author) (author :full-affirmative s67s)

### Example 5 (english_umr-0004, sentence 101)

Sentence: . . and they . . and then he . . you know they I don't they don't say thank you ,

(s101s / say-01
  :ARG0 (s101p / person
          :refer-person 3rd
          :refer-number plural)
  :ARG1 (s101t / thank-01
        :ARG0 s101p
        :ARG2 (s101p2 / person
                :refer-person 2nd
                :refer-number singular)
        :aspect state
        :quote s101s)
  :polarity -
  :aspect performance)

Document-level relations among its own nodes: (root :modal author) (author :full-negative s101s)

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

### Example 7 (english_umr-0004, sentence 26)

Sentence: And then while he's up in the ladder,

(s26h / have-temporal-91
  :ARG1 (s26e / event)
  :ARG2 (s26h2 / have-place-91
      :ARG1 (s26p / person
            :refer-person 3rd
            :refer-number singular)
      :ARG2 (s26u / up-03
            :ARG2 (s26l / ladder
                    :refer-number singular))
       :aspect state
      :modal-strength full-affirmative))

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s26h)

### Example 8 (english_umr-0004, sentence 63)

Sentence: and he puts it on his bicycle ,

(s63p / put-01
  :ARG0 (s63p2 / person
          :refer-person 3rd
          :refer-number singular)
  :ARG1 (s63t / thing)
  :ARG2 (s63b / bicycle
          :refer-number singular
          :possessor s63p2)
  :aspect performance)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s63p)

### Example 9 (english_umr-0004, sentence 87)

Sentence: I don't know .

(s87k / know-01
  :ARG0 (s87p / person
          :refer-person 1st
          :refer-number singular)
  :ARG1 (s87t / thing)
  :polarity -
  :aspect state)

Document-level relations among its own nodes: (root :modal author) (author :full-negative s87k)

### Example 10 (english_umr-0004, sentence 37)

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
