from tkinter import *
from tkinter import messagebox
import random

# ---------------------------- FUNCTIONS ---------------------------- #

def displayMenu():
    # This code displays the menu for selecting difficulty levels
    clear_frame()
    Label(window, text="DIFFICULTY LEVEL", font=("Arial", 18, "bold")).pack(pady=10)
    Button(window, text="1. Easy", width=20, command=lambda: start_quiz("easy")).pack(pady=5)
    Button(window, text="2. Moderate", width=20, command=lambda: start_quiz("moderate")).pack(pady=5)
    Button(window, text="3. Advanced", width=20, command=lambda: start_quiz("advanced")).pack(pady=5)
    Button(window, text="Quit", width=20, command=window.destroy).pack(pady=15)
    # This basically shows the main menu options to start or quit the game


def randomInt(level):
    # This code generates random integers based on chosen difficulty
    if level == "easy":
        return random.randint(1, 9), random.randint(1, 9)
    elif level == "moderate":
        return random.randint(10, 99), random.randint(10, 99)
    else:
        return random.randint(1000, 9999), random.randint(1000, 9999)
    # This shows how the difficulty level controls the size of the numbers


def decideOperation():
    # This code randomly chooses between addition and subtraction
    return random.choice(['+', '-'])


def displayProblem():
    # This code displays the next arithmetic question on screen
    global current_answer, attempt
    clear_frame()
    attempt = 1  # This basically resets the number of tries for this question

    num1, num2 = randomInt(difficulty)
    op = decideOperation()
    problem_text.set(f"{num1} {op} {num2} =")
    current_answer = num1 + num2 if op == '+' else num1 - num2
    # This shows how the program figures out the correct answer

    Label(window, text=f"Question {question_num}/10", font=("Arial", 14)).pack(pady=5)
    Label(window, text=problem_text.get(), font=("Arial", 24, "bold")).pack(pady=10)
    answer_entry.delete(0, END)
    answer_entry.pack(pady=5)
    Button(window, text="Submit", command=isCorrect).pack(pady=10)
    # This basically displays the problem and waits for the player's answer


def isCorrect():
    # This code checks the user’s answer and updates the score accordingly
    global score, question_num, attempt
    try:
        ans = int(answer_entry.get())
    except ValueError:
        messagebox.showinfo("Error", "Please enter a valid number!")
        return
    # This shows simple input validation to ensure a number is entered

    if ans == current_answer:
        # This code awards points depending on whether it’s the first or second try
        if attempt == 1:
            score += 10
            messagebox.showinfo("Correct!", "Correct! +10 points.")
        else:
            score += 5
            messagebox.showinfo("Correct!", "Correct on second try! +5 points.")
        next_question()
    else:
        # This basically handles incorrect answers
        if attempt == 1:
            attempt += 1
            messagebox.showinfo("Try again", "Incorrect! Try one more time.")
        else:
            messagebox.showinfo("Incorrect", f"Wrong again. The correct answer was {current_answer}.")
            next_question()


def next_question():
    # This code advances to the next question or ends the quiz
    global question_num
    question_num += 1
    if question_num <= 10:
        displayProblem()
    else:
        displayResults()
    # This shows automatic progression through all ten questions


def displayResults():
    # This code displays the final score and grade to the user
    clear_frame()
    grade = (
        "A+" if score >= 90 else
        "A" if score >= 80 else
        "B" if score >= 70 else
        "C" if score >= 60 else
        "D"
    )
    Label(window, text=f"Final Score: {score}/100", font=("Arial", 18, "bold")).pack(pady=10)
    Label(window, text=f"Grade: {grade}", font=("Arial", 16)).pack(pady=5)
    Button(window, text="Play Again", command=displayMenu).pack(pady=10)
    Button(window, text="Exit", command=window.destroy).pack(pady=10)
    # This basically shows the results screen and replay options


def start_quiz(level):
    # This code resets everything and starts a new game session
    global difficulty, score, question_num
    difficulty = level
    score = 0
    question_num = 1
    displayProblem()
    # This shows how a fresh game starts after choosing difficulty


def clear_frame():
    # This code clears the window before showing new widgets
    for widget in window.winfo_children():
        widget.pack_forget()
    # This basically ensures the interface stays clean between screens


# ---------------------------- MAIN WINDOW ---------------------------- #

window = Tk()
window.title("Arithmetic Quiz")
window.geometry("350x300")

# This code defines a shared variable to display math problems
problem_text = StringVar()

# This basically creates the entry box where users type their answers
answer_entry = Entry(window, font=("Arial", 16), justify='center')

# This shows initialization of important global variables
score = 0
question_num = 1
difficulty = "easy"
current_answer = 0
attempt = 1

# This basically starts the quiz by showing the difficulty menu
displayMenu()
window.mainloop()
