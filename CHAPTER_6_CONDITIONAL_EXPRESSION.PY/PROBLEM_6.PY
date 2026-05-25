'''CALCULATE THE GRADE OF A STUDENT BASED ON HIS MARKS IN PYTHON.
90-100=> EX
80-90=> A
70-80=> B
60-70=> C
50-60=> D
<50=> F'''

m=float(input("Enter the marks: "))
if m>=90 and m<=100:
    print("Grade: EX")
elif m>=80 and m<90:
    print("Grade: A")
elif m>=70 and m<80:
    print("Grade: B")
elif m>=60 and m<70:
    print("Grade: C")
elif m>=50 and m<60:
    print("Grade: D")
elif m<50:
    print("Grade: F")
else:
    print("Invalid marks entered.")
    