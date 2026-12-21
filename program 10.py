n=int(input("How many integers ?"))
values=[]
for i in range(n):
    values.append(int(input("Enter integer:")))

numbers=tuple(values)
print("Tuple         :",numbers)
print("Maximum value :",max(numbers))
print("Minimum value :",min(numbers))

item=int(input("Enter a value to count:"))
print("Count  :",numbers.count(item))

item2=int(input("Enter a value to find index:"))
print("Index  :",numbers.index(item2))

A={1,2,3,4,5}
B={4,5,6,7,8}
print("Set A:",A)
print("Set B:",B)

print("Union                 :",A|B)
print("Intersection          :",A&B)
print("Difference (A-B)      :",A-B)
print("Symmetric Difference  :",A^B)

employees={101:"Anil",102:"Bhavya",103:"Chetan"}
print("Initial     :",employees)

employees[104]="Deepa"
print("After add          :",employees)

employees[102]="Bhavya Rao"
print("After update       :",employees)

del employees[101]
print("After delete       :",employees)

eid=int(input("Enter Employee ID to search:"))
if eid in employees:
    print("Employees found:",employees[eid])
else:
    print("Employee not found")