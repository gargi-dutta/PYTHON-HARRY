'''WRITE A PROGRAM WHICH FINDS OUT WHETHER A GIVEN NAME IS PRESENT IN A LIST OR NOT.
UPPERCASE AND LOWERCASE SHOULD NOT MATTER.'''

name=["Harry","Rohan","Hammad","Shivam","Sachin"]
a=input("Enter the name you want to check: ")
#if a.lower() in [i.lower() for i in name]:   #if a.capitalize() in [i.capitalize() for i in name]:  #if a.title() in [i.title() for i in name]:
if a.capitalize() in [i.capitalize() for i in name]:
    print("The name is present in the list.")
else:
    print("The name is not present in the list.")