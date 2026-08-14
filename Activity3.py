def factorial(x):
    '''This is a recursive function to find the factorial of an integer'''

    if x==0 or x==1:
        return 1
    else:
        return x * factorial(x-1)

print(factorial.__doc__)
print("\nFactorial of 0 is", factorial(0))
print("Factorial of 1 is", factorial(1))
print("Factorial of 2 is", factorial(2))
print("Factorial of 5 is", factorial(5))
print("Factorial of 10 is", factorial(10))
print("Factorial of 100 is", factorial(100))