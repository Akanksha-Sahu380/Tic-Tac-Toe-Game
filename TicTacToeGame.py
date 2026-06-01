import tkinter as tk
from tkinter import messagebox
from datetime import datetime

current_player = "X"
winner = False


def check_winner():
    global winner

    winning_combinations = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for combo in winning_combinations:
        if buttons[combo[0]]["text"] == buttons[combo[1]]["text"] == buttons[combo[2]]["text"] != "":

            buttons[combo[0]].config(bg="green")
            buttons[combo[1]].config(bg="green")
            buttons[combo[2]].config(bg="green")

            winner = True

            player = buttons[combo[0]]["text"]

            label.config(text=f"Player {player} Wins!")

            messagebox.showinfo(
                "Tic-Tac-Toe",
                f"Player {player} Wins!"
            )

            return

    # Draw Check
    if all(btn["text"] != "" for btn in buttons) and not winner:
        winner = True
        label.config(text="Match Draw!")
        messagebox.showinfo(
            "Tic-Tac-Toe",
            "It's a Draw!"
        )


def button_click(index):
    if buttons[index]["text"] == "" and not winner:
        buttons[index]["text"] = current_player

        check_winner()

        if not winner:
            toggle_player()


def toggle_player():
    global current_player

    current_player = "O" if current_player == "X" else "X"

    label.config(
        text=f"Player {current_player}'s Turn"
    )


def reset_game():
    global current_player, winner

    current_player = "X"
    winner = False

    for btn in buttons:
        btn.config(
            text="",
            bg="SystemButtonFace"
        )

    label.config(
        text=f"Player {current_player}'s Turn"
    )


def update_time():
    current_time = datetime.now().strftime("%H:%M:%S")

    time_label.config(
        text=f"Time: {current_time}"
    )

    root.after(1000, update_time)


# Main Window
root = tk.Tk()

root.title("Tic-Tac-Toe")
root.geometry("420x500")
root.resizable(False, False)

# Game Buttons
buttons = [
    tk.Button(
        root,
        text="",
        font=("Arial", 25, "bold"),
        width=6,
        height=2,
        command=lambda i=i: button_click(i)
    )
    for i in range(9)
]

for i, btn in enumerate(buttons):
    btn.grid(
        row=i // 3,
        column=i % 3
    )

# Status Label
label = tk.Label(
    root,
    text=f"Player {current_player}'s Turn",
    font=("Arial", 16, "bold")
)

label.grid(
    row=3,
    column=0,
    columnspan=3,
    pady=10
)

# Restart Button
restart_btn = tk.Button(
    root,
    text="Restart Game",
    font=("Arial", 14),
    command=reset_game
)

restart_btn.grid(
    row=4,
    column=0,
    columnspan=3,
    pady=10
)

# Time Label
time_label = tk.Label(
    root,
    font=("Arial", 12)
)

time_label.grid(
    row=5,
    column=0,
    columnspan=3,
    pady=5
)

update_time()

root.mainloop()