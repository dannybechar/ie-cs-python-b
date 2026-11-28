# Mock quiz - strings + loops block. Solve on paper first, then type your answers here and run.
# Q1: check your trace table and output against this run. Try your Q1-e change here too.
# Q2: fill in the two blank lines for part a, then extend for b and c.

# --- Q1: the original program (check your trace table and output) ---
text = "a big day"
initials = text[0].upper()
count = 1
for i in range(len(text) - 1):
    if text[i] == " ":
        initials = initials + text[i + 1].upper()
        count = count + 1
print(initials)
print(count)

# --- Q1 e: paste your changed version here and check it prints A.B.D ---


# --- Q2 a: fill in the two blank lines (expected: mnpq) ---
text = "m1n6p4q9"
letters = ""
i = 0
while i < len(text):
    pass  # replace with your two lines
    i = i + 2
print(letters)

# --- Q2 b: add a digits string here (expected: mnpq / 1649) ---


# --- Q2 c: add a numeric total here instead of digits (expected: mnpq / 20) ---
