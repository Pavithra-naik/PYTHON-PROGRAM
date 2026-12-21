numbers=[10,40,20,50,30]
print("Original list:",numbers)

numbers.insert(2,99)       
print("After insert      :",numbers)

numbers.remove(50)
print("After delection   :",numbers)

numbers.sort()
print("Sorted (ascending):",numbers)

numbers.reverse()
print("Reversed          :",numbers)

names=("Rahul", "Divya", "Arjun", "Rahul", "Meena")
print("Tuple of names        :",names)
print("Total names           :",len(names))
print("Count of 'Rahul'      :",names.count("Rahul"))
print("Index of 'Arjun'      :",names.index("Arjun"))

Students={"4MT24EC001":"Rahul","4MT24EC002":"Divya"}
print("Initial dictionary :",Students)

Students["4MT24EC003"]="Arjun"
print("After adding       :",Students)

Students["4MT24EC001"]="Rahul Kumar"
print("After updating     :",Students)

del Students ["4MT24EC002"]
print("After deleting     :",Students)

print("All USNS(keys))    :",list(Students.keys()))
print("All Names(values)  :",list(Students.values()))

def display_list(my_list):
    print("list contents       :")
    for item in my_list:
        print(" ",item)
        
def display_tuple(my_tuple):
    print("Tuple contents      :")
    for item in my_tuple:
        print(" ",item)
        
def display_dict(my_dict):
    print("Dictionary contents :")
    for key, value in my_dict.items():
        print(" ",key,"->", value)
        
display_list([1,2,3])
display_tuple(("red", "green", "blue"))
display_dict({ "a" : 1, "b" : 2})



