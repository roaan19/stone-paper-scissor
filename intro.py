import tkinter as tk
import random

# Function to determine the winner
def determine_winner(user_choice):
    choices = ['Rock', 'Paper', 'Scissors']
    computer_choice = random.choice(choices)
    
    result_text = f"Your choice: {user_choice}\nComputer's choice: {computer_choice}\n"

    if user_choice == computer_choice:
        result_text += "It's a Tie!"
    elif (
        (user_choice == 'Rock' and computer_choice == 'Scissors') or
        (user_choice == 'Paper' and computer_choice == 'Rock') or
        (user_choice == 'Scissors' and computer_choice == 'Paper')
    ):
        result_text += "You Win!"
    else:
        result_text += "Computer Wins!"
    
    result_label.config(text=result_text)

# Create the main window
window = tk.Tk()
window.title("stone ,paper,scissor")
window.geometry("400x400")

# Heading label
heading = tk.Label(window, text="Rock, Paper, Scissors Game", font=("Arial", 16))
heading.pack(pady=20)

# Buttons for user choice
button_frame = tk.Frame(window)
button_frame.pack(pady=10)

rock_button = tk.Button(button_frame, text="Rock", width=10, command=lambda: determine_winner("Rock"))
paper_button = tk.Button(button_frame, text="Paper", width=10, command=lambda: determine_winner("Paper"))
scissors_button = tk.Button(button_frame, text="Scissors", width=10, command=lambda: determine_winner("Scissors"))

rock_button.grid(row=0, column=0, padx=5)
paper_button.grid(row=0, column=1, padx=5)
scissors_button.grid(row=0, column=2, padx=5)

# Label to display result
result_label = tk.Label(window, text="", font=("Arial", 14), pady=20)
result_label.pack()

# Run the app
window.mainloop()

