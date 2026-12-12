# If-time block after the worksheet: turn "is the dataset representative?" into numbers.
# No functions yet: each stage below replaces the stage before it.
# Warm-up: 5 of 50 kettle drawings are electric kettles. The program says "Balanced". Find the bug.


traditional = 45
electric = 5
total = traditional + electric
electric_share = electric / total * 100
print("Electric kettles:", electric_share, "%")
if electric_share > 20:
    print("Under-represented")
else:
    print("Balanced")


# Task 1: comment out the warm-up lines above, then write this stage below:
# read how many day, night and rain images a self-driving car was trained on (int, one input
# per group), print each group's share of the total in %, and print a warning for every group
# under 20%.
