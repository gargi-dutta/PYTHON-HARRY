'''6 STUDENT MARKS DISPAY IN A SORTED MANNER'''

marks_list=[]
for i in range(6):
    marks=int(input(f"Marks of student_{i+1}: "))
    marks_list.append(marks)
marks_list.sort()
print(marks_list)