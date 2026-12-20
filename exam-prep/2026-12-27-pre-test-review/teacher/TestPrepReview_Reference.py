# פתרונות מלאים לתרגול לקראת המבחן (27 Dec 2026) - למורה בלבד

# שאלה 1 - דוגמאות ערכים (יש ערכים נוספים אפשריים)
# א. num1 > 5 and num2 % 3 == 1          Yes: (6, 4)   No: (6, 5)
# ב. (num1 > 0 and num2 // num1 == 0) or num2 // 3 == 0   Yes: (5, 2)   No: (5, 10)
# ג. num1 // 10 == num2 % 10             Yes: (23, 12) No: (12, 5)
# ד. num1 // num2 == 1 or num1 % num2 == 1   Yes: (7, 6)   No: (10, 4)

# שאלה 2 - מה ידפיס
# א.
for i in range(5):
    if i % 1 == 0:
        print(i)
# 0 1 2 3 4

# ב.
for i in range(12, 1, -3):
    print(i)
# 12 9 6 3

# ג.
for i in range(1, 60):
    if i % 10 == i // 10:
        print(i)
# 11 22 33 44 55

# ד.
i = 1
while i < 10:
    if i % 3 == 1 or i % 4 == 0:
        print(i)
    i = i + 1
# 1 4 7 8

# ה.
i = 12
while i > 1:
    print(i)
    i = i - 3
# 12 9 6 3


# שאלה 3 - מה ידפיס
str1 = "Think"
str2 = "Brave"
print(str1[0] + str2[0])                  # TB
print(str1[-1] + str2[-1])                 # ke
print('g' in str1 or 'o' in str2)          # False
print(str1[1:3] + str2[1:3])               # hira
print(str1[::-1] + " " + str2[::-1])       # knihT evarB
if len(str1) == len(str2):                 # Same length
    print("Same length")
else:
    print("Different length")


# שאלה 4 - שלוש השגיאות הלוגיות (קוד כפי שניתן לתלמידים, לא לתיקון בקובץ זה):
#   def buggy(num):
#       min = 0                     # באג 1: ערך התחלתי שגוי - הספרות הן 0-9, אז min=0 אף פעם לא
#                                   #   גדול מספרה, וההשוואה בשורה (4.2) אף פעם לא מתקיימת
#       tmp = num
#       for i in range(4):
#           num = num % 10          # באג 2: צריך num = num // 10 (להזיז לספרה הבאה), לא num % 10
#           if min > tmp:           # באג 3: ההשוואה משתמשת ב-tmp הישן (מהאיטרציה הקודמת) -
#               min = tmp           #   היא צריכה לקרות אחרי עדכון tmp לספרה הנוכחית, לא לפני
#           tmp = num % 10
#       print(tmp)
#
# תיקון מוצע (אחד מכמה אפשריים):
def smallest_digit(num):
    min_digit = 9
    for i in range(4):
        digit = num % 10
        if digit < min_digit:
            min_digit = digit
        num = num // 10
    return min_digit


print(smallest_digit(9257))  # 2 - כפי שמצופה בדוגמה בשאלון
print(smallest_digit(5555))  # 5
print(smallest_digit(1234))  # 1


# שאלה 5 - פעולת חיזוק סיסמה
def change_password(password):
    temp = password[0].upper()
    temp = temp + password[1:]
    temp = temp.replace('a', '@')
    temp = temp.replace('i', '1')
    print(temp)


change_password("telaviv")   # Tel@v1v
change_password("mazaltov")  # M@z@ltov
change_password("security")  # Secur1ty


# שאלה 6 - פעולת בדיקת מספר ראשוני
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, num):
        if num % i == 0:
            return False
    return True


print(is_prime(2))   # True
print(is_prime(17))  # True
print(is_prime(4))   # False
print(is_prime(20))  # False
print(is_prime(1))   # False
