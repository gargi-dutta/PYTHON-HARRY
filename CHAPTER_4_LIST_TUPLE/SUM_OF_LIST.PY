''' SUM OF LIST WITH 4 NUMBERS'''
list=[]
sum=0
for i in range(4):
    num=int(input(f"Enter the number_{i+1}: "))
    list.append(num)
for num in list:
    sum+=num #sum=sum+num
print(f"The sum of the numbers is: {sum}")
