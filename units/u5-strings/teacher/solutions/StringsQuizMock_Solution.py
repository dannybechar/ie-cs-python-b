# Mock quiz (practice) - strings + loops block. Full solutions, plain code, no functions.
print("=== Q1 original ===")
text = "we go up"
initials = text[0].upper()
count = 1
for i in range(len(text) - 1):
    if text[i] == " ":
        initials = initials + text[i + 1].upper()
        count = count + 1
print(initials)
print(count)

print("=== Q1 d: modified (dot between initials) ===")
text = "we go up"
initials = text[0].upper()
count = 1
for i in range(len(text) - 1):
    if text[i] == " ":
        initials = initials + "." + text[i + 1].upper()
        count = count + 1
print(initials)
print(count)

print("=== Q1 e: bug, count starts at 0 instead of 1 ===")
text = "we go up"
initials = text[0].upper()
count = 0
for i in range(len(text) - 1):
    if text[i] == " ":
        initials = initials + text[i + 1].upper()
        count = count + 1
print(initials)
print(count)

print("=== Q2 ===")
text = "a.b,c!d?"
letters = ""
marks = ""
i = 0
while i < len(text):
    letters = letters + text[i]
    marks = marks + text[i + 1]
    i = i + 2
print(letters)
print(marks)
