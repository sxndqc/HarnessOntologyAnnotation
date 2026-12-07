### Example 1 (english_umr-0004, sentence 18)

Sentence: and one of the pears drops down to the floor ,

(s18d / drop-01
  :ARG1 (s18p / pear
          :quant 1
          :ARG2-of (s18i / include-91
                     :ARG1 (s18p2 / pear
                             :refer-number plural)))
  :ARG4 (s18f / floor
          :refer-number singular)
  :direction (s18d2 / down)
  :aspect performance)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s18d)

### Example 2 (english_umr-0004, sentence 10)

Sentence: And you watch him pluck a few pears ,

(s10w / watch-01
  :ARG0 (s10p / person
          :refer-person 2nd
          :refer-number singular)
  :ARG1 (s10p2 / pluck-01
          :ARG0 (s10p3 / person
                  :refer-person 3rd
                  :refer-number singular)
          :ARG1 (s10p4 / pear
                  :quant (s10a / a-few))
          :aspect activity
      :modal-strength full-affirmative)
  :aspect state)

Document-level relations among its own nodes: (s10w :overlap s10p2) (root :modal author) (author :full-affirmative s10w) (s10p :full-affirmative s10w) (s10w :unspecified s10p2) (author :full-affirmative s10p)

### Example 3 (english_umr-0004, sentence 52)

Sentence: u--m the movie was in color .

(s52h / have-mod-91
  :ARG1 (s52m2 / movie
          :refer-number singular)
  :ARG2 (s52c2 / color)
  :aspect state)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s52h)

### Example 4 (english_umr-0004, sentence 37)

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

### Example 5 (english_umr-0004, sentence 138)

Sentence: and that's the end of the movie .

(s138i2 / identity-91
        :ARG0 (s138t / thing
                :mod (s138t2 / that))
        :ARG1 (s138t3 / thing
                :ARG2-of (s138e / end-01
                        :ARG1 (s138m / movie
                                :refer-number singular)
                        :aspect performance))
        :aspect state)

Document-level relations among its own nodes: (s138t :overlap s138i2) (s138t :overlap s138e) (root :modal author) (author :full-affirmative s138e) (author :full-affirmative s138i2)

### Example 6 (english_umr-0004, sentence 9)

Sentence: plucking a pear from the tree .

(s9p / pluck-01
  :ARG0 (s9p2 / person)
  :ARG1 (s9p3 / pear
          :refer-number singular)
  :ARG2 (s9t / tree
          :refer-number singular)
  :aspect activity
  :modal-strength full-affirmative)

### Example 7 (english_umr-0004, sentence 36)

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

### Example 8 (english_umr-0004, sentence 22)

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

### Example 9 (english_umr-0004, sentence 15)

Sentence: A-nd u-h and then he gets down out of the tree ,

(s15g / get-05
  :ARG1 (s15p / person
          :refer-person 3rd
          :refer-number singular)
  :ARG2 (s15d / down)
  :source (s15t / tree
          :refer-number singular)
  :temporal (s15t2 / then)
  :aspect performance)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s15g)

### Example 10 (english_umr-0004, sentence 129)

Sentence: U-m and he's ge he's getting down out of the tree ,

(s129g / get-05
  :ARG1 (s129p / person
          :refer-person 3rd
          :refer-number singular)
  :ARG2 (s129d / down)
  :direction (s129o / out)
  :source (s129t / tree
            :refer-number singular)
  :aspect activity)

Document-level relations among its own nodes: (root :modal author) (author :full-affirmative s129g)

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
