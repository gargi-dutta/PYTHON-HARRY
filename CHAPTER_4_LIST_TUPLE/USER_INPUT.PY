'''7 FRUITES NAME IN A LIST BY USER INPUT'''
list=[]
for i in range(7):
    fruit = input(f"Enter the name of fruit {i+1}: ")
    list.append(fruit)
print("The list of fruits is:", list)