import time

questions = ("Question 1", "Question 2",
             "Question 3", "Question 4", "Question 5")

options = (
    ("A", "B", "C", "D"),
    ("A", "B", "C", "D"),
    ("A", "B", "C", "D"),
    ("A", "B", "C", "D"),
    ("A", "B", "C", "D")
)
anwers = ("D", "A", "B", "C", "D")
guesses = []
score = 0
question_num = 0

for que in questions:
    print("_______________")

    print(f"Score : {score}")

    print(que)
    for opt in options[question_num]:
        print(opt)
    guess = input("Choose answer : ").upper()
    guesses.append(guess)
    if guess == anwers[question_num]:
        score += 1
        print(f"Your answer is correct")
    else:
        print(f"Wrong! The correct answer is {anwers[question_num]}")
    print(f"Your score is :  {score}")
    question_num += 1
    time.sleep(2)

print("_________________________\nThe result are" )

print("The answer are : ", end = " ")
for answer in anwers:
    print(answer, end = " ")
print()
print("Your answer are : ", end = " ")
for guessss in guesses:
    print(guessss, end = " ")
print()
score = int((score/len(questions)) * 100)
print(f"The total score percent {score} %")
