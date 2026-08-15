'''
Write a program to read the text from a given file
'poems.txt' and find out 
whether it contains the word 'twinkle'.
'''


f= open("poems.txt")
a= f.read()
if("twinkle" in a):
    print("twinkle is in the file")
else:
    print("twinkle is not in the file")
f.close()