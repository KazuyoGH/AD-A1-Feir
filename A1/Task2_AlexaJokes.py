from tkinter import *
import random

# Load jokes from file.
def load_jokes(filename):
    jokes = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if "?" in line:
                    setup, punchline = line.split("?", 1)
                    jokes.append((setup + "?", punchline))
    except FileNotFoundError:
        print("Jokes file not found.")
    return jokes

# Picks a random joke.
def get_random_joke():
    global current_joke
    current_joke = random.choice(jokes)
    setup_label.config(text=current_joke[0])
    punchline_label.config(text="")  # Clear previous punchline

# Show the punchline.
def show_punchline():
    if current_joke:
        punchline_label.config(text=current_joke[1])

# Quit the program.
def quit_program():
    window.destroy()

# Main program.
jokes = load_jokes("A1\\randomJokes.txt")
current_joke = None

window = Tk()
window.title("Alexa Joke Teller")
window.geometry("500x200")

# Setup label
setup_label = Label(window, text="", font=("Arial", 14), wraplength=480, justify="center")
setup_label.pack(pady=20)

# Punchline label
punchline_label = Label(window, text="", font=("Arial", 12), wraplength=480, justify="center")
punchline_label.pack(pady=10)

# Buttons
button_frame = Frame(window)
button_frame.pack(pady=10)

next_button = Button(button_frame, text="Alexa tell me a Joke", command=get_random_joke)
next_button.grid(row=0, column=0, padx=10)

punchline_button = Button(button_frame, text="Show Punchline", command=show_punchline)
punchline_button.grid(row=0, column=1, padx=10)

quit_button = Button(button_frame, text="Quit", command=quit_program)
quit_button.grid(row=0, column=2, padx=10)

window.mainloop()
