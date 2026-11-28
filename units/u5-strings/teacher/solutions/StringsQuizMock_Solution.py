# Mock quiz (practice) - strings + loops block. Full solutions, plain code, no functions.
print("=== Q1 original ===")
text = "a big day"
initials = text[0].upper()
count = 1
for i in range(len(text) - 1):
    if text[i] == " ":
        initials = initials + text[i + 1].upper()
        count = count + 1
print(initials)
print(count)

print("=== Q1 e: modified (dot between initials) ===")
text = "a big day"
initials = text[0].upper()
count = 1
for i in range(len(text) - 1):
    if text[i] == " ":
        initials = initials + "." + text[i + 1].upper()
        count = count + 1
print(initials)
print(count)

print("=== Q1 f: logical bug, count starts at 0 instead of 1 ===")
text = "a big day"
initials = text[0].upper()
count = 0   # the bug: should be 1
for i in range(len(text) - 1):
    if text[i] == " ":
        initials = initials + text[i + 1].upper()
        count = count + 1
print(initials)
print(count)

print("=== Q2 a: letters only ===")
text = "m1n6p4q9"
letters = ""
i = 0
while i < len(text):
    letters = letters + text[i]
    i = i + 2
print(letters)

print("=== Q2 b: letters and digits ===")
text = "m1n6p4q9"
letters = ""
digits = ""
i = 0
while i < len(text):
    letters = letters + text[i]
    digits = digits + text[i + 1]
    i = i + 2
print(letters)
print(digits)

print("=== Q2 c: letters and the numeric sum of the digits ===")
text = "m1n6p4q9"
letters = ""
total = 0
i = 0
while i < len(text):
    letters = letters + text[i]
    total = total + int(text[i + 1])
    i = i + 2
print(letters)
print(total)
