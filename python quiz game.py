  # Python quiz game


questions= ("how many elements are in periodic table?: " ,
            "which lays largest eggs?:",
            "which is the most abudant gas in the earth's atmosphere?:")

options= (("A. 116","B. 117","C. 118","D. 119"),
          ("A. Whale","B. Crocodile","C. Elephant","D. OStrich"),
          ("A. Nitogen","B. oxygen","C. CO^2","D. Hydrogen"))

answers = ("C", "D", "A")
guesses = []
score = 0
question_num = 0


for question in questions:
    print("--------------------------------")
    print(question)

    for option in options[question_num]:
        print(option)

    guess = input("Enter (A, B, C, D):").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("correct")
    else:
        print("Incorrect")
        print(f"{answers[question_num]} is the correct answer")


    question_num += 1


print("------------------------------------")
print("               Result               ")
print("------------------------------------")


print("answers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()


print("your answers:", end="")
for guess in guesses:
    print(guess, end=" ")

print()



score = int(score / len(questions)*100)
print(f"your score {score}%")
