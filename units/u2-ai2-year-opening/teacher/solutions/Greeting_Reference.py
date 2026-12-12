# Lessons 3.0-3.1 - reference for the teacher. No functions: the class has not learned def yet
# (the AI2 year-opening block comes before the functions block (lessons 4.1-4.6) in the schedule).
# Classic code: every line of the greeting was written by a person, so the same answers always give
# the same greeting. Each stage replaces the one before it - run ONE stage at a time: put a # in
# front of every other stage's lines before running this file.


# Warm-up, explained: the variable name was typed inside the quotes, so Python printed the word
# "friend" itself. Fix: build the text with + and leave the variable outside the quotes.
friend = input("Friend's name: ")
print("Happy birthday, " + friend + "!")


# Task 1: two print lines - the output never changes.
# print("Happy birthday, Grandma Sarah!")
# print("I wish you health and happiness!")


# Task 2: input + if / else - two possible greetings, both written in advance by a person.
# sender = input("Who is wishing? (grandson/granddaughter): ")
# print("Happy birthday, Grandma Sarah!")
# if sender == "grandson":
#     print("Your grandson wishes you health and happiness!")
# else:
#     print("Your granddaughter wishes you health and happiness!")


# Task 3: the hobby is joined into the sentence with + - more personal, but still the exact same
# output for the exact same answers, every single time.
sender = input("Who is wishing? (grandson/granddaughter): ")
hobby = input("What does Grandma Sarah love to do? ")
print("Happy birthday, Grandma Sarah!")
print("I wish you lots of joy with " + hobby + "!")
if sender == "grandson":
    print("Your grandson wishes you health and happiness!")
else:
    print("Your granddaughter wishes you health and happiness!")


# If time: one more question and one more rule, added on top of Task 3.
# sender = input("Who is wishing? (grandson/granddaughter): ")
# hobby = input("What does Grandma Sarah love to do? ")
# age = int(input("How old is Grandma Sarah? "))
# print("Happy birthday, Grandma Sarah!")
# print("I wish you lots of joy with " + hobby + "!")
# if age >= 80:
#     print("Eighty years or more of wisdom - what a gift!")
# if sender == "grandson":
#     print("Your grandson wishes you health and happiness!")
# else:
#     print("Your granddaughter wishes you health and happiness!")
