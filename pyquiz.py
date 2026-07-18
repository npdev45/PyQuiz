import random

class PyQuiz:
    def __init__(self, questions):
        """Initialize the quiz with a list of questions."""
        self.questions = questions
        self.score = 0
        self.total_questions = len(questions)
    
    def display_question(self, question_num, question_data):
        """Display a single question and get user's answer."""
        print(f"\n--- Question {question_num} of {self.total_questions} ---")
        print(question_data['question'])
        
        # Display options
        for i, option in enumerate(question_data['options'], 1):
            print(f"{i}. {option}")
        
        # Get user input
        while True:
            try:
                answer = int(input("\nYour answer (enter the number): "))
                if 1 <= answer <= len(question_data['options']):
                    return answer - 1  # Convert to 0-indexed
                else:
                    print(f"Please enter a number between 1 and {len(question_data['options'])}")
            except ValueError:
                print("Invalid input. Please enter a number.")
    
    def run_quiz(self):
        # Run the quiz and calculate the score.
        print("=" * 50)
        print("Welcome to the Quiz!")
        print("=" * 50)
        
        for i in range(1, len(self.questions) + 1):
            # Get a random question from the collection of questions
            rand_i = random.randint(0, len(self.questions) - 1)      # Get a random index from the available indecies
            current_question = self.questions.pop(rand_i)
            #print("rand_i: " + str(rand_i))

            # Display the question, then get the user's answer and the correct answer to it
            user_answer = self.display_question(i, current_question)
            correct_answer = current_question['correct']
            
            if user_answer == correct_answer:
                print("✓ Correct!")
                self.score += 1
            else:
                print(f"✗ Incorrect. The correct answer is: {current_question['options'][correct_answer]}")
        
        self.display_results()
    
    def display_results(self):
        """Display the final score and results."""
        percentage = (self.score / self.total_questions) * 100
        
        print("\n" + "=" * 50)
        print("Quiz Complete!")
        print("=" * 50)
        print(f"Your Score: {self.score} out of {self.total_questions}")
        print(f"Percentage: {percentage:.1f}%")
        
        # Performance feedback
        if percentage == 100:
            print("🌟 Perfect score! Excellent work!")
        elif percentage >= 80:
            print("🎉 Great job!")
        elif percentage >= 60:
            print("👍 Good effort! Keep practicing.")
        else:
            print("📚 Keep learning! Try again to improve your score.")
        print("=" * 50)


# The line if __name__ == "__main__": in Python checks whether the current script
# is being run directly or imported as a module, executing the indented code only in the former case.
if __name__ == "__main__":
    # Define your quiz questions
    quiz_questions = [
        {
            'question': 'What is the capital of France?',
            'options': ['London', 'Berlin', 'Paris', 'Madrid'],
            'correct': 2  # Index of correct answer (0-indexed)
        },
        {
            'question': 'Which planet is known as the Red Planet?',
            'options': ['Venus', 'Mars', 'Jupiter', 'Saturn'],
            'correct': 1
        },
        {
            'question': 'What is the largest ocean on Earth?',
            'options': ['Atlantic Ocean', 'Indian Ocean', 'Arctic Ocean', 'Pacific Ocean'],
            'correct': 3
        },
        {
            'question': 'Who wrote "Romeo and Juliet"?',
            'options': ['Mark Twain', 'William Shakespeare', 'Jane Austen', 'Charles Dickens'],
            'correct': 1
        },
        {
            'question': 'What is the chemical symbol for Gold?',
            'options': ['Go', 'Gd', 'Au', 'Ag'],
            'correct': 2
        },
    ]
    
    # Create and run the quiz
    quiz = PyQuiz(quiz_questions)
    quiz.run_quiz()