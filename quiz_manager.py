from quiz import Quiz

class QuizManager:
    def __init__(self):
        self.categories = {
            "Science": "science.txt",
            "Math": "math.txt",
            "History": "history.txt"
        }

    def select_category(self):
        print("\nAvailable Categories:")
        for i, cat in enumerate(self.categories, start=1):
            print(f"{i}. {cat}")

        while True:
            try:
                choice = int(input("Select a category (1-3): ")) - 1
                if 0 <= choice < len(self.categories):
                    return list(self.categories.keys())[choice]
                print("Invalid choice.")
            except ValueError:
                print("Enter a valid number.")

    def run(self):
        category = self.select_category()
        quiz = Quiz(category)
        quiz.load_questions(self.categories[category])

        if quiz.questions:
            quiz.start_quiz()
            quiz.show_result()
        else:
            print("No questions found for this category.")
