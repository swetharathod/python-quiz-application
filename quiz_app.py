import tkinter as tk
from tkinter import messagebox
import random

# -------------------- Quiz Data --------------------
QUIZ_DATA = [
    {
        "question": "What is the output of 3 + 3 * 2?",
        "options": ["7", "12", "9", "6"],
        "answer": 0
    },
    {
        "question": "Which keyword is used to define a function in Python?",
        "options": ["func", "define", "def", "function"],
        "answer": 2
    },
    {
        "question": "What does len() do in Python?",
        "options": ["Returns length", "Returns index", "Returns type", "Returns last value"],
        "answer": 0
    },
    {
        "question": "Which data type is immutable?",
        "options": ["List", "Set", "Tuple", "Dictionary"],
        "answer": 2
    },
    {
        "question": "What is the output of 'Hello'[::-1]?",
        "options": ["olleH", "Hello", "Error", "H"],
        "answer": 0
    }
]


# -------------------- Main Application --------------------
class QuizGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Quiz Game")
        self.root.geometry("520x420")
        self.root.resizable(False, False)

        self.score = 0
        self.q_index = 0
        self.time_limit = 20
        self.remaining_time = self.time_limit

        random.shuffle(QUIZ_DATA)

        self.create_ui()
        self.load_question()

    # -------------------- UI --------------------
    def create_ui(self):
        self.frame = tk.Frame(self.root, padx=20, pady=20)
        self.frame.pack(expand=True, fill="both")

        self.progress_label = tk.Label(self.frame, font=("Arial", 11, "italic"))
        self.progress_label.pack(anchor="w")

        self.question_label = tk.Label(
            self.frame, wraplength=450, font=("Arial", 14, "bold")
        )
        self.question_label.pack(pady=15)

        self.option_buttons = []
        for i in range(4):
            btn = tk.Button(
                self.frame,
                width=40,
                font=("Arial", 11),
                command=lambda idx=i: self.check_answer(idx),
            )
            btn.pack(pady=5)
            self.option_buttons.append(btn)

        self.timer_label = tk.Label(self.frame, font=("Arial", 12, "bold"), fg="red")
        self.timer_label.pack(pady=10)

    # -------------------- Quiz Logic --------------------
    def load_question(self):
        if self.q_index >= len(QUIZ_DATA):
            self.end_quiz()
            return

        self.remaining_time = self.time_limit

        question_data = QUIZ_DATA[self.q_index]

        self.progress_label.config(
            text=f"Question {self.q_index + 1} of {len(QUIZ_DATA)}"
        )
        self.question_label.config(text=question_data["question"])

        for i, option in enumerate(question_data["options"]):
            self.option_buttons[i].config(text=option)

        self.update_timer()

    def update_timer(self):
        self.timer_label.config(text=f"⏱ Time left: {self.remaining_time}s")

        if self.remaining_time > 0:
            self.remaining_time -= 1
            self.timer_id = self.root.after(1000, self.update_timer)
        else:
            self.q_index += 1
            self.load_question()

    def check_answer(self, selected_index):
        if hasattr(self, "timer_id"):
            self.root.after_cancel(self.timer_id)

        correct_index = QUIZ_DATA[self.q_index]["answer"]
        if selected_index == correct_index:
            self.score += 1

        self.q_index += 1
        self.load_question()

    def end_quiz(self):
        messagebox.showinfo(
            "Quiz Completed",
            f"🎉 Your Score: {self.score}/{len(QUIZ_DATA)}",
        )
        self.root.destroy()


# -------------------- Run App --------------------
if __name__ == "__main__":
    root = tk.Tk()
    app = QuizGame(root)
    root.mainloop()
