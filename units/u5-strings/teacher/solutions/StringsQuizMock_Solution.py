# Mock quiz (practice) - strings + loops block. Full solutions, plain code, no functions.
print("=== Q1 original ===")
text = "a big day"
result = text[0].upper()
count = 1
for i in range(len(text) - 1):
    if text[i] == " ":
        result = result + text[i + 1].upper()
        count = count + 1
print(result)
print(count)

print("=== Q1 e: modified (dot between letters) ===")
text = "a big day"
result = text[0].upper()
count = 1
for i in range(len(text) - 1):
    if text[i] == " ":
        result = result + "." + text[i + 1].upper()
        count = count + 1
print(result)
print(count)

print("=== Q1 f: logical bug, count starts at 0 instead of 1 ===")
text = "a big day"
result = text[0].upper()
count = 0   # the bug: should be 1
for i in range(len(text) - 1):
    if text[i] == " ":
        result = result + text[i + 1].upper()
        count = count + 1
print(result)
print(count)

print("=== Q2 a: first letter of each group ===")
text = "ab3cd5ef2"
result = ""
i = 0
while i < len(text):
    result = result + text[i]
    i = i + 3
print(result)

print("=== Q2 b: both letters of each group ===")
text = "ab3cd5ef2"
result = ""
i = 0
while i < len(text):
    result = result + text[i] + text[i + 1]
    i = i + 3
print(result)

print("=== Q2 c: both letters and the numeric sum of the digits ===")
text = "ab3cd5ef2"
result = ""
total = 0
i = 0
while i < len(text):
    result = result + text[i] + text[i + 1]
    total = total + int(text[i + 2])
    i = i + 3
print(result)
print(total)
