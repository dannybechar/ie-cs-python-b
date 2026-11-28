# Quiz Q1 (strings + loops block) - full solutions, plain code, no functions.
print("=== Q1 a ===")
word = "PaPaya"
count = 0
for ch in word.lower():
    if ch == "a":
        count = count + 1
print(count)

print("=== Q1 b (bug: IndexError, range(len(word) + 1)) ===")
word = "guitar"
for i in range(len(word)):
    print(word[i])

print("=== Q1 c ===")
word = "guitar"
found = -1
for i in range(len(word)):
    if word[i] == "i" and found == -1:
        found = i
print(found)

print("=== Q2 a ===")
text = "mississippi"
i = 0
total = 0
while i < len(text) - 1:
    if text[i:i + 2] == "is":
        total = total + 1
    i = i + 1
print(total)

print("=== Q2 b (bug: missing i = i + 1, fixed here) ===")
text = "violin"
i = 0
while i < len(text):
    print(text[i])
    i = i + 1

print("=== Q2 c ===")
text = "mississippi"
new_text = ""
i = 0
while i < len(text):
    if text[i] == "s":
        new_text = new_text + "z"
    else:
        new_text = new_text + text[i]
    i = i + 1
print(new_text)

print("=== Q3 a ===")
text = "abracadabra"
count = 0
for ch in text:
    if ch == "a":
        count = count + 1
print(count)

print("=== Q3 b ===")
text = "abracadabra"
found = -1
for i in range(len(text)):
    if text[i] == "c" and found == -1:
        found = i
print(found)

print("=== Q3 c ===")
text = "abracadabra"
count = 0
for i in range(len(text) - 1):
    if text[i:i + 2] == "ab":
        count = count + 1
print(count)

print("=== Q4 a ===")
text = "hippopotamus"
i = 0
while i < len(text):
    print(text[i])
    i = i + 1

print("=== Q4 b ===")
text = "hippopotamus"
i = 0
count = 0
while i < len(text):
    if text[i] == "p":
        count = count + 1
    i = i + 1
print(count)

print("=== Q4 c ===")
text = "hippopotamus"
i = 0
last = -1
while i < len(text):
    if text[i] == "o":
        last = i
    i = i + 1
print(last)
