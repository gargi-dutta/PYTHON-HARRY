'''WAP TO FIND WHEATHER A GIVEN USERNAME CONTAINTS LESS THAN 10 CHARACTERS OR NOT.'''

username = input("Enter the username: ")
if len(username) < 10:
    print("Username is valid.")
else:
    print("Username is invalid.")