while True:
    print("__________MENU___________")
    print("1. check if the number is even or odd")
    print("2. To find the largest of three numbers") 
    print("3. To generate the multiplication table")
    print("4. To display all numbers within a given range")
    print("5. To exit the program")
    choice=int(input("Enter your choice  :"))
    if choice==1:
        num=int(input("Enter the number to check if it is even or odd"))
        if num%2==0:
            print(f"number {num} is even")
        else:
            print(f"number {num} is odd")
    elif choice==2:
        a=int(input("Enter the first number       :"))
        b=int(input("Enter the second number      :"))
        c=int(input("Enter the third number       :"))
        if a>=b and a>=c:
            print("Largest number is              :",a)
        elif b>=a and b>=c:
            print("Largest number is              :",b)
        else:
            print("Largest number is              :",c)
    elif choice==3:
        num=int(input("Enter a number             :"))
        for i in range(1,11):
            print(num,"x",i,"=",num*i)
    elif choice==4:
        Start=int(input("Enter the starting number:"))
        End=int(input("Enter the ending number    :"))
        print("Prime numbers are                  :")
        for num in range(Start,End+1):
            if num>1:
                for i in range (2,num):
                    if num%i==0:
                        break
                    else:
                        print(num)
    elif choice==5:
        print("Exiting the program")
        break                    
        
        
        
            
    