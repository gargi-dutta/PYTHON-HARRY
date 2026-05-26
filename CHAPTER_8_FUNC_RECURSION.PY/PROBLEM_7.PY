'''TO REMOVE GIVEN WORD FROM LIST AND STRIP IT AT THE SAME TIME'''

def remove_and_strip(lst, word):
    n=[]
    for i in lst:
        if not(i==word):
            n.append(i.strip(word))
    return n
lst = ["rohan","bitan","gagan"]
print(remove_and_strip(lst, "an"))