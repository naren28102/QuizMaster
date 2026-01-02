class Question:
    def __init__(self, question_text, options, correct_option):
        self.question_text = question_text
        self.options = options
        self.correct_option = correct_option  # Index of correct answer (0-based)

    def is_correct(self, choice):
        """
        Check if user's choice matches the correct option
        """
        return choice == self.correct_option
