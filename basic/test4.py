def word_count(word, check):
    total = 0
    for w in word:
        if check == w:
            total += 1
            print(w)
    print(total)
    
word = "banana"
check = "a"
word_count(word, check)



def word_count(word):
    total_word = 0
    for w in word:
        total_word += 1
    print(total_word)
        
word = "banana"
word_count(word)
