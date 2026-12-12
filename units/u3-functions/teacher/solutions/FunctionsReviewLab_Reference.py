# Reference solutions for assessment/functions-review-lab-he.md, one function per question.

# 1. daily wage
def daily_wage(hours, rate):
    return hours * rate


print(daily_wage(8, 45))
print(daily_wage(5, 60))

# 2. passed or failed
def passed(score):
    return score >= 60


if passed(85):
    print("עבר")
else:
    print("נכשל")

if passed(45):
    print("עבר")
else:
    print("נכשל")

# 3. the cheaper of two prices
def cheaper(price1, price2):
    if price1 < price2:
        return price1
    else:
        return price2


print(cheaper(80, 55))
print(cheaper(30, 30))

# 4. rectangle area
def area(length, width):
    return length * width


print(area(6, 3))
print(area(10, 10))

# 5. price with tax, reading a global without changing it
base_price = 200


def price_with_tax():
    return base_price + 40


print(price_with_tax())
base_price = 100
print(price_with_tax())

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
