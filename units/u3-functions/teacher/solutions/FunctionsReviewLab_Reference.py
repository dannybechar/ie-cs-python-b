# Reference solutions for assessment/functions-review-lab-he.md, one function per question.

# 1. daily wage
def daily_wage(hours, rate):
    return hours * rate


print(daily_wage(8, 45))
print(daily_wage(5, 60))

# 2. the cheaper of two prices
def cheaper(price1, price2):
    if price1 < price2:
        return price1
    else:
        return price2


print(cheaper(80, 55))
print(cheaper(25, 70))
print(cheaper(30, 30))

# 3. passed or failed
def passed(score):
    return score >= 60


if passed(59):
    print("עבר")
else:
    print("נכשל")

if passed(60):
    print("עבר")
else:
    print("נכשל")

if passed(61):
    print("עבר")
else:
    print("נכשל")

# 4. find and fix the bug: arguments were passed in the wrong order
def change(paid, price):
    return paid - price


result = change(35, 50)
print(result)  # -15, the bug: paid and price are swapped

result = change(50, 35)
print(result)  # 15, fixed

# 5. price with tax, reading a global without changing it
base_price = 200


def price_with_tax():
    return base_price + 40


print("Original price:", base_price)
print("Price with tax:", price_with_tax())
print("Original price:", base_price)

base_price = 100
print("Original price:", base_price)
print("Price with tax:", price_with_tax())
print("Original price:", base_price)

# 6. a global visit counter
visits = 0


def record_visit():
    global visits
    visits = visits + 1


record_visit()
print(visits)

record_visit()
record_visit()
print(visits)

# 7. optional challenge: functions working together
def coin_points(coins):
    return coins * 10


def level_points(levels):
    return levels * 50


def total_score(coins, levels):
    return coin_points(coins) + level_points(levels)


print(total_score(4, 2))
print(total_score(0, 3))
print(total_score(5, 0))
