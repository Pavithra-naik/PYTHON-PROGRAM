def factorial (n):
    result=1
    for i in range(1,n+1):
        result=result*i
    return result
num=int(input("Enter a number:"))
print("Factorial of",num,"is",factorial(num))

def simple_interest(principal, rate=5.0, time=1.0):
    return (principal * rate * time) / 100
print("SI(default rate=5% & time=1year):",simple_interest(1000))
print("SI(principal=1000, rate=7.5%, time=3years):",simple_interest(1000, 7.5, 3))

square=lambda x:x*x

num=int(input("Enter a number:"))
print("Square of",num,"is",square(num))

import mymath

a=float(input("Enter first number:"))
b=float(input("Enter second number:"))

print("Addition:",mymath.add(a,b))
print("Subtraction:",mymath.subtract(a,b))
print("Multiplication:",mymath.multiply(a,b))
print("Division:",mymath.divide(a,b))