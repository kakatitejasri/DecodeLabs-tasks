## The General Knowledge QUIZ GAME ##
questions = ("How many districts are in telangana?: ",
             "What is largest country in the world?: ",
             "How many bones are in the human body?: ",
             "What is the largest planet in the solar system?: ",
             "How many countries in the world?: ")
options = (("A.31", "B.32", "C.33", "D.28"),
           ("A.India", "B.Russian", "C.China", "D.USA"),
           ("A.206", "B.208", "C.202", "D.204"),
           ("A.Venus", "B.Mercury", "C.Earth", "D.Jupiter"),
           ("A.198", "B.200", "C.192", "D.195"))
answers = ("C", "B", "A", "D", "D")
guesses = []
score = 0
question_num = 0
for question in questions:
    print("---------------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter (A, B, C, D): ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("CORRECT!")
    else:
        print("INCORRECT!")
        print(f"{answers[question_num]} is the correct answer")
    question_num += 1

print("---------------------------")
print("         RESULTS         ")
print("---------------------------")

print("answers:", end="")
for answer in answers:
    print(answer, end=" ")
print()

print("guesses:", end="")
for guess in guesses:
    print(guess, end=" ")
print()

score = int(score / len(questions) * 100)
print(f"Your score is: {score}")