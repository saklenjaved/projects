def space_count(sentence, check, check2):
    total = 0
    for w in sentence:
        if check == w:
            total += 1
        if check2 == w:
           total += 1 
    print(total)


sentence = "My name is Saklen"
check = " "
check2 = "a"
space_count(sentence, check, check2)
