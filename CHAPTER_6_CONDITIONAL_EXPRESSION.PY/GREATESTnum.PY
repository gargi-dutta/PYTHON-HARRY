'''WRITE A PYTHON PROGRAM TO FIND THE GREATEST OF FOUR NUMBERS ENTERED BY THE USERS.'''

n1=float(input("Enter the first number: "))
n2=float(input("Enter the second number: "))
n3=float(input("Enter the third number: "))
n4=float(input("Enter the fourth number: "))
if(n1>n2) and (n1>n3) and (n1>n4):
    print("The greatest number is n1: ",n1)
elif(n2>n1) and (n2>n3) and (n2>n4):
    print("The greatest number is n2: ",n2)    
elif(n3>n1) and (n3>n2) and (n3>n4):
    print("The greatest number is n3: ",n3)
elif(n4>n1) and (n4>n2) and (n4>n3):
    print("The greatest number is n4: ",n4) 