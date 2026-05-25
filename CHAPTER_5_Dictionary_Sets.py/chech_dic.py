s=set()
s.add(18) #int
s.add(18.0) #float, 18.0 is considered equal to 18 in a set, so it will not be added as a unique element
s.add('18') #str, '18' is considered different from 18, so it will be added as a unique element
print(s)
print(len(s)) # Output will be 2, because 18 and '18' are considered different, but 18.0 is not added as a unique element