'''COUNT THE NUMBER ZERO FOLLOWING THE TUPLE
a=(7,0,8,0,0,9)'''

a=(7,0,8,0,0,9)
count=0
for num in a:
    if num==0:
        count+=1
print(f"The number of zeros in the tuple is: {count}") # f" means formatted string literal, it allows you to embed expressions inside string literals, using curly braces {}. The expressions are evaluated at runtime and then formatted using the format() protocol."

# a=(7,0,8,0,0,9)
# n=a.count(0)
# print(n)
