def cube(number):
    return number*number*number

def by_3(number):
    if number % 3 == 0:
        print(f"{number} is divisible by 3")
        return cube(number)
    else:
        return False

number = int(input("Enter a whole number: "))
print(by_3(number))