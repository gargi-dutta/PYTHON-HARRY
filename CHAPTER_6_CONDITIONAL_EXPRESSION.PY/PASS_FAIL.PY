'''WRITE A PROGRAM TO FIND OUT WHEATHER A STUDENT HAS PASSED AND FAILD IF IT 
REQUIRES A TOTAL OF 40% AND AT LEAST 33% IN EACH SUBJECT TO PASS. 
ASSUME 3 SUBJECTS AND TAKE MARKS AS INPUT FROM THE USER.'''

marks1=int(input("Enter the marks of subject 1: "))
marks2=int(input("Enter the marks of subject 2: "))
marks3=int(input("Enter the marks of subject 3: "))

total_percentage=(100*(marks1+marks2+marks3))/300

if(total_percentage>=40 and marks1>=33 and marks2>=33 and marks3>=33):
    print("Congratulations! You have passed the exam: ",total_percentage)
else: 
    print("Sorry! You have failed the exam: ",total_percentage)