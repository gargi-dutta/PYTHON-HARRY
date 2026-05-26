'''CONVERT INCHES TO CENTIMETERS'''

def i_to_c(i):
    return i * 2.54
i=float(input("Enter the length in inches: "))
c=i_to_c(i)
print(f"{round(c, 2)} centimeters")