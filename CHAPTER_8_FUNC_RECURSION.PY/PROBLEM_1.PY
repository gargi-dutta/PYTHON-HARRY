# Program to find greatest of three numbers using function

def greatest_of_three(a, b, c):
    if a >= b and a >= c:
        return a
    elif b >= a and b >= c:
        return b
    else:
        return c

# Taking input from user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

# Calling function and printing result
print("The greatest of the three numbers is:", greatest_of_three(num1, num2, num3))
