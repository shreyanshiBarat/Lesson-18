def math_words():
 ctr = 0
 lst=[]
 words=['aba','upset','qpq','anxious','playful','wow']
 for word in words:
   if len(word) > 1 and word[0]==word[-1]:
    ctr += 1
    lst.append(word)

    print("List of words with first and last charecter same\n", lst)
    return ctr
   
count=math_words()
print("Number of words having first and last charecter same:", count)