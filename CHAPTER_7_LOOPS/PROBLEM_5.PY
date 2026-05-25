'''WRITE A PROGRAM TO PRINT THE SUM OF FIRST N NATURAL NUMBERS USING WHILE LOOP.'''

n=int(input("Enter a number:"))
i=1
sum=0
while i<=n:
    sum+=i
    i+=1 
print("The sum of first",n,"natural numbers is:",sum)
