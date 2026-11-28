print("Welcome to Python Quiz Game!")

score = 0

questions = [
    {
        "question": "1. Which language are we learning?",
        "options": ["a) Java", "b) Python", "c) C++"],
        "answer": "b"
    },
    {
        "question": "2. Which symbol is used for comments in Python?",
        "options": ["a) #", "b) //", "c) @"],
        "answer": "a"
    },
    {
        "question": "3. Which function displays output?",
        "options": ["a) input()", "b) print()", "c) scan()"],
        "answer": "b"
    }
]

for q in questions:
    print("\n" + q["question"])

    for option in q["options"]:
        print(option)

    answer = input("Enter your answer (a/b/c): ").lower()

    if answer == q["answer"]:
        print("Correct answer!")
        score += 1
    else:
        print("Wrong answer!")

print("\nQuiz Completed!")
print("Your Score:", score, "/", len(questions))
