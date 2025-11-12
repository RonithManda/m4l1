def match(word):
    count=0
    list1=[]
    for x in word:
        if x[0]==x[-1] and len(x)>1:
            count+=1
            list1.append(x)
    print("word(s) matching are:",list1)
    return count
word=["aba","abc","xyz","12321"]
print("total number of palindromic words are:",match(word))