'''FOR N=3
  *
 ***
*****
'''
n=int(input("Enter a number:"))
for i in range(1,n+1):
    print(" "*(n-i),end="") #end="" is used to print the next print statement in the same line.
    print("*"*(2*i-1),end="")
    print("\n")