student=input("Enter a student name:")
m1=int(input("Enter student mark in subject 1:"))
m2=int(input("Enter student mark in subject 2:"))
m3=int(input("Enter student mark in subject 3:"))
m4=int(input("Enter student mark in subject 4:"))
total=m1+m2+m3+m4
average=total/4
print("  STUDENT PROGRESS REPORT")
if average>=75:
    print("student name is=",student)
    print("total mark is=",total)
    print("average mark is=",average)
    print(f"student {student} has grade A")
elif average>=60 and average<75:
    print("student name is=",student)
    print("total mark is=",total)
    print("average mark is=",average)
    print(f"student {student} has grade B")
elif average>=50 and average<60:
    print("student name is=",student)
    print("total mark is=",total)
    print("average mark is=",average)
    print(f"student {student} has grade C")
elif average>=40 and average<50:
    print("student name is=",student)
    print("total mark is=",total)
    print("average mark is=",average)
    print(f"student {student} has grade D")
else:
    print("student name is=",student)
    print("total mark is=",total)
    print("average mark is=",average)
    print(f"student {student} is fail")