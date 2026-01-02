from question import Question

class Quiz:
    def __init__(self, category):
        self.category = category
        self.questions = []
        self.score = 0

    def load_questions(self, filename):
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                for line in f:
                    parts = line.strip().split('|')
                    if len(parts) == 6:
                        q_text = parts[0]
                        options = parts[1:5]
                        correct_index = int(parts[5])
                        self.questions.append(
                            Question(q_text, options, correct_index)
                        )

            print(f"Loaded {len(self.questions)} questions from {filename}")

        except FileNotFoundError:
            print(f"Error: File {filename} not found!")

    def start_quiz(self):
        print(f"\nStarting Quiz: {self.category}")
        print("=" * 30)

        for idx, q in enumerate(self.questions, start=1):
            print(f"\nQ{idx}: {q.question_text}")
            for i, option in enumerate(q.options):
                print(f"{i+1}. {option}")

            while True:
                try:
                    choice = int(input("Your answer (1-4): ")) - 1
                    if 0 <= choice < 4:
                        break
                    print("Choose a number between 1 and 4")
                except ValueError:
                    print("Invalid input!")

            if q.is_correct(choice):
                print("Correct!")
                self.score += 1
            else:
                print(f"Wrong! Correct answer: {q.options[q.correct_option]}")

    def show_result(self):
        total = len(self.questions)
        percentage = (self.score / total) * 100 if total else 0

        print("\n" + "=" * 30)
        print(f"Score: {self.score}/{total}")
        print(f"Percentage: {percentage:.2f}%")

        if percentage >= 80:
            print("Feedback: Excellent!")
        elif percentage >= 50:
            print("Feedback: Good Job!")
        else:
            print("Feedback: Try Again!")
