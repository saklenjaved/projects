def word_count(sentense, alphabet, space):
    total = 0
    parking = 0
    for w in sentense:
        if w == alphabet:
            total += 1
        if w == space:
            parking += 1
    print(parking)
    print(total)
    

sentense = "saklen and sameer went to mall and sat on sofa and ate sweets."
alphabet = "s"
space = " "
word_count(sentense, alphabet, space)



