'''WAP USING FUNCTION TO FIND GREATEST OF THREE NUMBERS.'''
   
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))
def greatest_of_three(num1, num2, num3):
    if num1 >= num2 and num1 >= num3:
        return num1
    elif num2 >= num1 and num2 >= num3:
        return num2
    else:
        return num3
print("The greatest of the three numbers is:", greatest_of_three(num1, num2, num3))