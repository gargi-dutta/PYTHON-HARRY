'''CREATE A EMPTY DICTIONARY.ALLOW 4 FRIENDS TO ENTER THEIR FAVORITE LANGUAGES AS VALUES AND USE KEYS  AS THEIR NAMES . ASSUME THAT THE NAMES ARE UNIQUE.'''

d={}
for i in range(4):
    name=input("Enter your name: ")
    language=input("Enter your favorite programming language: ")
    d.update({name:language})   #d[name]=language

print(d)

'''IF THE NAME OF THE 2 FRIENDS NMAE ARE SAME.WHAT WILL HAPPEN TO THIS PROGRAM?'''

# Enter your name: GARGI
# Enter your favorite programming language: PYTHON
# Enter your name: GARGI
# Enter your favorite programming language: C
# Enter your name: ANISH
# Enter your favorite programming language: C++
# Enter your name: TINA
# Enter your favorite programming language: JAVA
# {'GARGI': 'C', 'ANISH': 'C++', 'TINA': 'JAVA'}