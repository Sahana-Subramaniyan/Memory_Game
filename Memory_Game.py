
import tkinter as tk
from tkinter import messagebox
import random
import time

# ---------------- GAME SETTINGS ----------------

BG = "#F5F0FF"
CARD = "#FFFFFF"
PURPLE = "#9B7EBD"
DARK = "#493B5A"
MATCH = "#C7E8D5"
WRONG = "#F7D6DF"

root = tk.Tk()
root.title("Memory Match")
root.geometry("850x650")
root.configure(bg=BG)
root.resizable(False, False)

score = 0
attempts = 0
selected = []
matched = set()
buttons = []
start_time = None
game_active = False
locked = False

# Two number grids
numbers1 = list(range(1, 10))
numbers2 = list(range(1, 10))


# ---------------- GAME FUNCTIONS ----------------

def start_game():

    global score, attempts, selected, matched
    global start_time, game_active, locked
    global numbers1, numbers2, buttons

    score = 0
    attempts = 0
    selected = []
    matched = set()
    locked = False
    game_active = True

    numbers1 = list(range(1, 10))
    numbers2 = list(range(1, 10))

    random.shuffle(numbers1)
    random.shuffle(numbers2)

    start_time = time.time()

    score_label.config(text="Score: 0")
    attempts_label.config(text="Attempts: 0")

    for widget in game_frame.winfo_children():
        widget.destroy()

    buttons = [[], []]

    for grid_index in range(2):

        for r in range(3):
            row_buttons = []

            for c in range(3):

                index = r * 3 + c

                btn = tk.Button(
                    game_frame,
                    text="?",
                    font=("Arial", 20, "bold"),
                    bg=CARD,
                    fg=PURPLE,
                    activebackground="#E7DDF5",
                    width=5,
                    height=2,
                    relief="flat",
                    bd=0,
                    command=lambda g=grid_index, i=index:
                        select_card(g, i)
                )

                btn.grid(
                    row=r,
                    column=grid_index * 3 + c,
                    padx=8,
                    pady=8
                )

                row_buttons.append(btn)

            buttons[grid_index].extend(row_buttons)

    update_timer()


def select_card(grid, index):

    global attempts, selected, locked

    if not game_active or locked:
        return

    key = (grid, index)

    if key in matched or key in selected:
        return

    number = numbers1[index] if grid == 0 else numbers2[index]

    buttons[grid][index].config(
        text=str(number),
        bg="#E7DDF5",
        fg=DARK
    )

    selected.append(key)

    if len(selected) == 2:

        attempts += 1
        attempts_label.config(text=f"Attempts: {attempts}")

        first = selected[0]
        second = selected[1]

        n1 = numbers1[first[1]] if first[0] == 0 else numbers2[first[1]]
        n2 = numbers1[second[1]] if second[0] == 0 else numbers2[second[1]]

        if n1 == n2:

            matched.add(first)
            matched.add(second)

            for g, i in selected:
                buttons[g][i].config(
                    bg=MATCH,
                    fg="#286044",
                    state="disabled"
                )

            global score
            score += 1
            score_label.config(text=f"Score: {score}")

            selected = []

            if score == 9:
                finish_game()

        else:
            locked = True
            root.after(700, hide_cards)


def hide_cards():

    global selected, locked

    for grid, index in selected:
        buttons[grid][index].config(
            text="?",
            bg=CARD,
            fg=PURPLE
        )

    selected = []
    locked = False


def update_timer():

    if game_active:

        elapsed = int(time.time() - start_time)
        minutes = elapsed // 60
        seconds = elapsed % 60

        timer_label.config(
            text=f"Time: {minutes:02d}:{seconds:02d}"
        )

        root.after(1000, update_timer)


def finish_game():

    global game_active

    game_active = False

    elapsed = int(time.time() - start_time)

    messagebox.showinfo(
        "Congratulations!",
        f"You completed the game!\n\n"
        f"Score: {score}/9\n"
        f"Attempts: {attempts}\n"
        f"Time: {elapsed} seconds"
    )


# ---------------- USER INTERFACE ----------------

title = tk.Label(
    root,
    text="MEMORY MATCH",
    font=("Arial", 26, "bold"),
    bg=BG,
    fg=DARK
)
title.pack(pady=(25, 5))

subtitle = tk.Label(
    root,
    text="Find all the matching numbers!",
    font=("Arial", 12),
    bg=BG,
    fg="#81758F"
)
subtitle.pack(pady=5)

info_frame = tk.Frame(root, bg=BG)
info_frame.pack(pady=20)

score_label = tk.Label(
    info_frame,
    text="Score: 0",
    font=("Arial", 13, "bold"),
    bg=BG,
    fg=DARK
)
score_label.grid(row=0, column=0, padx=30)

attempts_label = tk.Label(
    info_frame,
    text="Attempts: 0",
    font=("Arial", 13, "bold"),
    bg=BG,
    fg=DARK
)
attempts_label.grid(row=0, column=1, padx=30)

timer_label = tk.Label(
    info_frame,
    text="Time: 00:00",
    font=("Arial", 13, "bold"),
    bg=BG,
    fg=DARK
)
timer_label.grid(row=0, column=2, padx=30)

game_frame = tk.Frame(root, bg=BG)
game_frame.pack(pady=20)

button_frame = tk.Frame(root, bg=BG)
button_frame.pack(pady=15)

restart_button = tk.Button(
    button_frame,
    text="RESTART GAME",
    font=("Arial", 12, "bold"),
    bg=PURPLE,
    fg="white",
    activebackground="#8263A6",
    activeforeground="white",
    relief="flat",
    padx=25,
    pady=12,
    command=start_game
)
restart_button.pack()

start_game()

root.mainloop()
