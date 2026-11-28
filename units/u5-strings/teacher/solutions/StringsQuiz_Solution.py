# Quiz Q1 (strings + loops block) - full solutions, plain code, no functions.
print("=== Q1 original ===")
text = "AAbbAAcc".lower()
result = text[0]
count = 0
for i in range(1, len(text)):
    if text[i] == text[i - 1]:
        count = count + 1
    else:
        result = result + text[i]
print(result)
print(count)

print("=== Q1 d: modified (append * on a repeat) ===")
text = "AAbbAAcc".lower()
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

print("=== Q1 e: bug, range(1, len(text) + 1) crashes ===")
text = "AAbbAAcc".lower()
result = text[0]
count = 0
for i in range(1, len(text)):
    if text[i] == text[i - 1]:
        count = count + 1
    else:
        result = result + text[i]
# for i in range(1, len(text) + 1):   # the bug: at i == len(text), text[i] is out of range

print("=== Q2 ===")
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
