'''
* * *
*   *
* * *
'''
n=int(input("Enter a number:"))
for i in range(1,n+1):
    if i==1 or i==n:
        print("*"*n,end="")
    else:
        print("*" ,end="")
        print(" "*(n-2),end="") # n-2 is used to print the spaces in between the stars.
        print("*",end="") #end="" is used to print the next print statement in the same line.   
    print("")

