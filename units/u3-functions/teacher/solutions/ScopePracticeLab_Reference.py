# Reference solutions for assessment/scope-practice-lab-he.md, one function per question.

# 1. movie ticket price, reading a global without changing it
ticket_price = 45


def total_for_people(people):
    return people * ticket_price


print(total_for_people(3))
print(total_for_people(5))

# 2. a global step counter
steps = 0


def add_steps(n):
    global steps
    steps = steps + n


add_steps(1000)
print(steps)

add_steps(500)
add_steps(2500)
print(steps)

# 3. find and fix the bug: forgot `global`, so the assignment creates a
# local `balance` that is read before it has a value (UnboundLocalError)
balance = 100


def deposit(amount):
    global balance
    balance = balance + amount


deposit(50)
print(balance)

deposit(25)
print(balance)

# 4. optional challenge: functions working together
def bread_cost(loaves):
    return loaves * 8


def delivery_fee(distance):
    return distance * 3


def order_total(loaves, distance):
    return bread_cost(loaves) + delivery_fee(distance)


print(order_total(2, 5))
print(order_total(4, 0))
print(order_total(0, 10))
