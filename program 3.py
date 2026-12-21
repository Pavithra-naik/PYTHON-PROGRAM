a=float(input("Enter the value of a:  "))
b=float(input("Enter the value of b:  "))
sum=a+b
multiplication=a*b
division=a/b
floordivision=a//b
modulus=a%b
exponentiation=a**b
print("\n ~~ Arithmetic Operations ~~")
print("\n Addition of "+str(a)+" and "+str(b)+" is          :",sum)
print("\n Multiplication of "+str(a)+" and "+str(b)+" is    :",multiplication)
print("\n Division of "+str(a)+" and "+str(b)+" is          :","%.2f" %division)
print("\n Floor Division of "+str(a)+" and "+str(b)+" is    :",floordivision)
print("\n Modulus of "+str(a)+" and "+str(b)+" is           :",modulus)
print("\n Exponentiation of "+str(a)+" and "+str(b)+" is    :","%.2f" %exponentiation)