# Mock quiz - strings + loops block. Solve on paper first, then type your answers here and run.
# Q1: check your trace table and output against this run. Try your Q1-d change here too.
# Q2: write your while loop below.

# --- Q1: the original program (check your trace table and output) ---
text = "we go up"
initials = text[0].upper()
count = 1
for i in range(len(text) - 1):
    if text[i] == " ":
        initials = initials + text[i + 1].upper()
        count = count + 1
print(initials)
print(count)

# --- Q1 d: paste your changed version here and check it prints W.G.U ---


# --- Q2: write your while loop here ---
text = "a.b,c!d?"
