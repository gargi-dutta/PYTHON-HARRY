friends = ["Apple", "Orange", 5, 345.06, False, "Aakash", "Rohan"]
print(friends)
friends.append("Harry")
print(friends)

l1 = [1, 34,62, 2, 6, 11]

l1.sort() #output: [1, 2, 6, 11, 34, 62]
print(l1)

l1.reverse() #output: [62, 34, 11, 6, 2, 1]
print(l1)

l1.insert(2, 333333) # Insert 333333 such that its index in the list is 3  #output: [62, 34, 333333, 11, 6, 2, 1]
print(l1)

value = l1.pop(3)
print(value) #output: 11
print(l1) #output: [62, 34, 333333, 6, 2, 1]