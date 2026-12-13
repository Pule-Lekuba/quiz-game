class Quiz:
    def __init__(self, questions):
        self.questions = questions
        self.score = 0

    def ask(self, item):
        answer = input(item["q"] + " ").strip().lower()
        if answer == item["a"].strip().lower():
            self.score += 1
            print("Correct!")
        else:
            print("Wrong! The answer was", item["a"])

    def run(self, count):
        for item in self.questions[:count]:
            self.ask(item)
        print("Score:", self.score)


questions = [
    {"q": "What is 2 + 2?", "a": "4"},
    {"q": "Simplify 2x+3+4x-4.", "a": "6x-1"},
    {"q": "What does ni hao mean?", "a": "hello"},
]

while True:
    while True:
        try:
            count = int(input("How many questions? "))
            break
        except ValueError:
            print("Please type a whole number.")

    quiz = Quiz(questions)
    quiz.run(count)

    try:
        with open("highscore.txt") as f:
            best = int(f.read())
    except FileNotFoundError:
        best = 0

    if quiz.score > best:
        print("New high score!")
        with open("highscore.txt", "w") as f:
            f.write(str(quiz.score))

    again = input("Play again? (y/n) ").strip().lower()
    if again != "y":
        break