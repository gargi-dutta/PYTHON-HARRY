friends = ["Apple", "Orange", 5, 345.06, False, "Aakash", "Rohan"]

print(friends[0]) #OUTPUT: Apple

friends[0] = "Grapes" # Unlike Strings lists are mutable
print(friends) #OUTPUT: ['Grapes', 'Orange', 5, 345.06, False, 'Aakash', 'Rohan']

print(friends[0]) #OUTPUT: Grapes
print(friends[1:4]) #OUTPUT: ['Orange', 5, 345.06]