# Mock quiz (practice) - strings + loops block. Full solutions, plain code, no functions.
print("=== Q1 a ===")
word = "AvocAdo"
count = 0
for ch in word.lower():
    if ch == "a":
        count = count + 1
print(count)

print("=== Q1 b (bug: IndexError, range(len(word) + 1)) ===")
word = "pepper"
for i in range(len(word)):
    print(word[i])

print("=== Q1 c ===")
word = "pepper"
found = -1
for i in range(len(word)):
    if word[i] == "e" and found == -1:
        found = i
print(found)

print("=== Q2 a ===")
text = "kokomo"
i = 0
total = 0
while i < len(text) - 1:
    if text[i:i + 2] == "ko":
        total = total + 1
    i = i + 1
print(total)

print("=== Q2 b (bug: missing i = i + 1, fixed here) ===")
text = "lantern"
i = 0
while i < len(text):
    print(text[i])
    i = i + 1

print("=== Q2 c ===")
text = "kokomo"
new_text = ""
i = 0
while i < len(text):
    if text[i] == "o":
        new_text = new_text + "0"
    else:
        new_text = new_text + text[i]
    i = i + 1
print(new_text)

print("=== Q3 a ===")
text = "kalamazoo"
count = 0
for ch in text:
    if ch == "a":
        count = count + 1
print(count)

print("=== Q3 b ===")
text = "kalamazoo"
found = -1
for i in range(len(text)):
    if text[i] == "z" and found == -1:
        found = i
print(found)

print("=== Q3 c ===")
text = "kalamazoo"
count = 0
for i in range(len(text) - 1):
    if text[i:i + 2] == "oo":
        count = count + 1
print(count)

print("=== Q4 a ===")
text = "popsicle"
i = 0
while i < len(text):
    print(text[i])
    i = i + 1

print("=== Q4 b ===")
text = "popsicle"
i = 0
count = 0
while i < len(text):
    if text[i] == "p":
        count = count + 1
    i = i + 1
print(count)

print("=== Q4 c ===")
text = "popsicle"
i = 0
last = -1
while i < len(text):
    if text[i] == "p":
        last = i
    i = i + 1
print(last)
