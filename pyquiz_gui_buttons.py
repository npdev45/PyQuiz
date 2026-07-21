import tkinter as tk
from tkinter import messagebox
import random
from pyquiz import PyQuiz

class PyQuizGUI:
    def __init__(self, root, questions):
        self.root = root
        self.root.title("PyQuiz")
        self.root.geometry("600x400")
        self.root.config(bg="#f0f0f0")
        
        self.quiz = PyQuiz(questions.copy())
        self.current_question_index = 0
        self.selected_answer = tk.IntVar(value=-1)
        
        self.setup_ui()
        self.load_question()
    
    def setup_ui(self):
        """Create the main UI layout"""
        # Progress label
        self.progress_label = tk.Label(
            self.root, 
            text="", 
            bg="#f0f0f0", 
            font=("Arial", 10)
        )
        self.progress_label.pack(pady=10)
        
        # Question label
        self.question_label = tk.Label(
            self.root,
            text="",
            bg="#f0f0f0",
            font=("Arial", 14, "bold"),
            wraplength=550,
            justify="left"
        )
        self.question_label.pack(pady=20)
        
        # Frame for buttons
        self.options_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.options_frame.pack(pady=20)
    
    def load_question(self):
        """Load the current question"""
        if self.current_question_index >= len(self.quiz.questions):
            self.show_results()
            return
        
        question_data = self.quiz.questions[self.current_question_index]
        
        # Update progress
        self.progress_label.config(
            text=f"Question {self.current_question_index + 1} of {self.quiz.total_questions}"
        )
        
        # Update question
        self.question_label.config(text=question_data['question'])
        
        # Clear previous buttons
        for widget in self.options_frame.winfo_children():
            widget.destroy()
        
        # Create buttons for each option
        for i, option in enumerate(question_data['options']):
            btn = tk.Button(
                self.options_frame,
                text=option,
                command=lambda answer=i: self.submit_answer(answer),
                bg="#2196F3",
                fg="white",
                font=("Arial", 11),
                padx=20,
                pady=15,
                width=40
            )
            btn.pack(pady=10)
    
    def submit_answer(self, user_answer):
        """Handle answer submission"""
        question_data = self.quiz.questions[self.current_question_index]
        correct_answer = question_data['correct']
        
        if user_answer == correct_answer:
            self.quiz.score += 1
            messagebox.showinfo("Correct!", "✓ Your answer is correct!")
        else:
            correct_option = question_data['options'][correct_answer]
            messagebox.showinfo(
                "Incorrect",
                f"✗ Incorrect!\nThe correct answer is: {correct_option}"
            )
        
        self.current_question_index += 1
        self.load_question()
    
    def show_results(self):
        """Display final results"""
        percentage = (self.quiz.score / self.quiz.total_questions) * 100
        
        # Clear the frame
        for widget in self.root.winfo_children():
            widget.destroy()
        
        # Results label
        results_label = tk.Label(
            self.root,
            text="Quiz Complete!",
            bg="#f0f0f0",
            font=("Arial", 18, "bold")
        )
        results_label.pack(pady=20)
        
        # Score label
        score_label = tk.Label(
            self.root,
            text=f"Your Score: {self.quiz.score} out of {self.quiz.total_questions}\n({percentage:.1f}%)",
            bg="#f0f0f0",
            font=("Arial", 14)
        )
        score_label.pack(pady=10)
        
        # Feedback
        if percentage == 100:
            feedback = "🌟 Perfect score! Excellent work!"
        elif percentage >= 80:
            feedback = "🎉 Great job!"
        elif percentage >= 60:
            feedback = "👍 Good effort! Keep practicing."
        else:
            feedback = "📚 Keep learning! Try again to improve your score."
        
        feedback_label = tk.Label(
            self.root,
            text=feedback,
            bg="#f0f0f0",
            font=("Arial", 12)
        )
        feedback_label.pack(pady=10)
        
        # Exit button
        exit_btn = tk.Button(
            self.root,
            text="Exit",
            command=self.root.quit,
            bg="#f44336",
            fg="white",
            font=("Arial", 12, "bold"),
            padx=20,
            pady=10
        )
        exit_btn.pack(pady=20)


if __name__ == "__main__":
    # Define quiz questions
    quiz_questions = [
        {
            'question': 'What is the capital of France?',
            'options': ['London', 'Berlin', 'Paris', 'Madrid'],
            'correct': 2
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
    
    # Create and run the GUI
    root = tk.Tk()
    gui = PyQuizGUI(root, quiz_questions)
    root.mainloop()
