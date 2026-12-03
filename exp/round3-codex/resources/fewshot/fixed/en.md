Sentences chosen to cover the main kinds of construction (2), then a whole short document.
### Example (english_umr-0004, sentence 27)

```
Words: let's see is it while he's up in the ladder ?

# sentence level graph:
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

# document level annotation (this sentence's part):
(s27s0 / sentence
  :modal ((root :modal author)
          (author :neutral-affirmative s27h2)
          (author :neutral-affirmative s27u2)
          (author :partial-affirmative s27s))
  :coref ((s27p :subset-of s14p)
          (s26p :same-entity s27p2)
          (s26l :same-entity s27l)
          (s26h :same-event s27h2)
          (s26e :same-event s27e)))
```

### Example (english_umr-0004, sentence 107)

```
Words: and the g guy on the bike gives the other kids gives the kid that returns his hat . . three pears to share with his buddies.

# sentence level graph:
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

# document level annotation (this sentence's part):
(s107s0 / sentence
  :temporal ((s106b :after s107g)
        (s107g :before s107r)
        (s107g :after s107s))
  :modal ((root :modal author)
        (author :full-affirmative s107r)
        (author :full-affirmative s107s)
        (author :full-affirmative s107g))
  :coref ((s106p2 :same-entity s107g2)
        (s105b :same-entity s107b)
        (s97t :subset-of s107p)
        (s106p :same-entity s107k)
        (s106h :same-entity s107h2)
        (s104p2 :same-entity s107p2)))
```

### A whole short document (english_umr-0002, 2 sentences), with its document-level relations

### Sentence (english_umr-0002, sentence 1)

```
Words: Lindsay left in order to eat lunch .

# sentence level graph:
(s1l / leave-02
    :ARG0 (s1p / person
        :name (s1n / name :op1 "Lindsay"))
    :aspect performance
    :purpose (s1e / eat-01
        :ARG0 s1p
        :ARG1 (s1l2 / lunch)
        :aspect performance))

# document level annotation (this sentence's part):
(s1s0 / sentence
    :temporal ((document-creation-time :before s1l)
            (s1l :after s1e))
    :modal ((root :modal author)
            (author :full-affirmative s1l)
            (author :full-negative s1e)))
```

### Sentence (english_umr-0002, sentence 2)

```
Words: If it rains , Alana won't water the plants .

# sentence level graph:
(s2w / water-01
    :ARG0 (s2p / person
        :name (s2n / name :op1 "Alana"))
    :ARG1 (s2p2 / plant
        :refer-number plural)
    :condition (s2r / rain-01
        :aspect process)
    :aspect performance)

# document level annotation (this sentence's part):
(s2s0 / sentence
    :temporal ((document-creation-time :after s2w)
            (document-creation-time :after s2r))
    :modal ((root :modal author)
            (author :full-affirmative s2r)
            (author :full-negative s2w)))
```

