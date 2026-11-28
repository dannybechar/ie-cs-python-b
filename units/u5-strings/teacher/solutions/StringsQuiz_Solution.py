# Quiz Q1 (strings + loops block) - full solutions, plain code, no functions.
print("=== Q1 original ===")
text = "AaabbCaac".lower()
result = text[0]
count = 0
for i in range(1, len(text)):
    if text[i] == text[i - 1]:
        count = count + 1
    else:
        result = result + text[i]
print(result)
print(count)

print("=== Q1 e: modified (append * on a repeat) ===")
text = "AaabbCaac".lower()
result = text[0]
count = 0
for i in range(1, len(text)):
    if text[i] == text[i - 1]:
        count = count + 1
        result = result + "*"
    else:
        result = result + text[i]
print(result)
print(count)

print("=== Q1 f: logical bug, compares to text[0] instead of text[i - 1] ===")
text = "AaabbCaac".lower()
result = text[0]
count = 0
for i in range(1, len(text)):
    if text[i] == text[0]:   # the bug: should be text[i - 1]
        count = count + 1
    else:
        result = result + text[i]
print(result)
print(count)

print("=== Q2 a: letters only ===")
text = "a3b7c2d5"
letters = ""
i = 0
while i < len(text):
    letters = letters + text[i]
    i = i + 2
print(letters)

print("=== Q2 b: letters and digits ===")
text = "a3b7c2d5"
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
text = "a3b7c2d5"
letters = ""
total = 0
i = 0
while i < len(text):
    letters = letters + text[i]
    total = total + int(text[i + 1])
    i = i + 2
print(letters)
print(total)
