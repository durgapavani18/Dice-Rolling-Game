questions = ("What does HTTP stand for in web technology?: ",
                       "Which protocol is used to send emails?: ",
                       "Which of these is a front-end JavaScript framework?: ",
                       "What does URL stand for?: ",
                       "Which of these is a cybersecurity threat?: ")

options = (("A. HyperText Transfer Protocol", "B. High-Tech Transmission Protocol", "C. Hyperlink Text Transfer Program", "D. Host Transfer Text Protocol"),
                   ("A. FTP", "B. SMTP", "C. HTTP", "D. SSH"),
                   ("A. Django", "B. Flask", "C. React", "D. Laravel"),
                   ("A. Uniform Resource Locator", "B. universal routing Link", "C. User Reference Line", "D. Unified Resource Language"),
                   ("A. firewall", "B. VPN", "C. Phishing", "D. HTTPS"))

answers = ("A", "B", "C", "A", "C")
guesses = []
score = 0
question_num = 0

for question in questions:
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

print("       RESULTS        ")

print("answers: ", end="")
for answer in answers:
    print(answer, end=" ")
print()

print("guesses: ", end="")
for guess in guesses:
    print(guess, end=" ")
print()

score = int(score / len(questions) * 100)
print(f"Your score is: {score}%")