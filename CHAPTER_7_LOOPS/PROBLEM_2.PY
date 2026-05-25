'''greet all the name in list(l) and which starts with 's' '''
l = ["Harry", "Soham", "Sachin", "Rahul"]
for name in l:
    if name.startswith("S"):
        print(f"Hello, {name}!")