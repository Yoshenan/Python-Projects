questions = (
    "How many letters in ahhahahahjahjshsj ?", 
    "What is 5**5**4?" , 
    "Who is founder of Macintosh?" , 
    "How many bones in human body?"
)

options = (
    ("A.5" , "B.6" , "C.9" , "D.10"), 
    ("A.infinite" , "B.625**4" , "C.not sure" , "D.non existent"), 
    ("A.Jeff bezoz" , "B.bill gates" , "C.steve jobs" , "D.Thomas edison"), 
    ("A.235" , "B.1000" , "C.50" , "D.1123")
)

answers = ("B" , "B" , "C" , "A")
score = 0
guesses = []

for question_num in range(len(questions)):
    print("-------------------------------")
    print(questions[question_num])
    
    for option in options[question_num]:
        print(option)

    guess = input("Enter (A, B, C, D): ").upper()
    guesses.append(guess)

    if guess == answers[question_num]:
        score += 1
        print("Correct ")
    else:
        print("Wrong ")
    print(f"{answers[question_num]} is the correct answer\n")

print("---------------")
print("    RESULTS    ")
print("---------------")

print("Answers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()

print("Guesses: ", end="")
for guess in guesses:
    print(guess, end=" ")
print()

score_percent = int(score / len(questions) * 100)
print(f"\nYour score is: {score_percent}%")
