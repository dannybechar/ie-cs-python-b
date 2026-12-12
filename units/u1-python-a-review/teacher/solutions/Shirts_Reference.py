# Lessons 1.0-1.1 - reference solutions for the teacher.
# One function per task (define -> call, from Python A).
# Run ONE task at a time: remove the # from one call at the bottom.


# Warm-up: range(2, 20, 2) stops BEFORE 20, so 20 is never printed.
# Fix: range(2, 22, 2) (or any stop from 21 to 22).
def even_numbers():
    for num in range(2, 22, 2):
        print(num)


# Task 1: 0 counts as "+"
def sign_reader():
    count = int(input("How many numbers: "))
    for i in range(count):
        num = int(input("Number: "))
        if num >= 0:
            print("+")
        else:
            print("-")


# Task 2: a counter that grows only when the condition is True
def divisible_by_5():
    count = int(input("How many numbers: "))
    total = 0
    for i in range(count):
        num = int(input("Number: "))
        if num % 5 == 0:
            print(num, "- Divided by 5")
            total = total + 1
        else:
            print(num, "- Not divided by 5")
    print("Total divided by 5:", total)


# Task 3: print(..., end="") keeps every copy on the same line
def echo():
    ch = input("Character: ")
    count = int(input("How many times: "))
    for i in range(count):
        print(ch, end="")
    print()


# If time: num % 10 is the last digit, num // 10 % 10 the middle one, num // 100 the first
def digit_sums():
    count = int(input("How many numbers: "))
    for i in range(count):
        num = int(input("Three-digit number: "))
        ones = num % 10
        tens = num // 10 % 10
        hundreds = num // 100
        print("Sum of digits:", ones + tens + hundreds)


# even_numbers()
sign_reader()
# divisible_by_5()
# echo()
# digit_sums()
