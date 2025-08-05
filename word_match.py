def match_word(words):
    ctr = 0
    lst = []
    for word in words:
        if len(word) > 1 and word[0] == word[-1]:
            ctr += 1
        return ctr, lst
        lst.append(word)

count = match_word(["aba", "xyz", "aca", "bad", "ban"])
print("The count of words with the same first and last letter is: ", count)