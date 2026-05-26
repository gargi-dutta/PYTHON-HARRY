'''USING FUNTION CELSIUS TO FAHRENHEIT CONVERSION'''

def c_to_f(c):
    return (c * 9/5) + 32
c=int(input("Enter temperature in Celsius: "))
f = c_to_f(c)
print(f"{round(f,2)}°F")