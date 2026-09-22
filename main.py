import tkinter as tk
from tkinter import messagebox


# ─────────────────────────────────────────────
# WINDOW
# ─────────────────────────────────────────────

root = tk.Tk()
root.title("🗺️ Lost Treasure Adventure")
root.geometry("850x650")
root.resizable(False, False)
root.configure(bg="#10131a")


# ─────────────────────────────────────────────
# COLORS
# ─────────────────────────────────────────────

BG = "#10131a"
PANEL = "#181d27"
TEXT = "#f5f5f5"
MUTED = "#aab2c0"
BUTTON = "#252d3a"
BUTTON_HOVER = "#344154"
GOLD = "#f5c542"
GREEN = "#42d392"
RED = "#ff5c5c"
BLUE = "#4da6ff"


# ─────────────────────────────────────────────
# GAME DATA
# ─────────────────────────────────────────────

player_name = ""


# ─────────────────────────────────────────────
# CLEAR SCREEN
# ─────────────────────────────────────────────

def clear_screen():
    for widget in content_frame.winfo_children():
        widget.destroy()


# ─────────────────────────────────────────────
# STORY TEXT
# ─────────────────────────────────────────────

def show_story(text):
    story_label.config(text=text)


# ─────────────────────────────────────────────
# BUTTON CREATOR
# ─────────────────────────────────────────────

def create_choice(text, command, emoji=""):
    button = tk.Button(
        content_frame,
        text=f"{emoji} {text}",
        command=command,
        font=("Segoe UI", 13, "bold"),
        bg=BUTTON,
        fg=TEXT,
        activebackground=BUTTON_HOVER,
        activeforeground=TEXT,
        relief="flat",
        bd=0,
        cursor="hand2",
        padx=25,
        pady=12,
        width=25
    )

    button.pack(pady=8)

    def on_enter(event):
        button.config(bg=BUTTON_HOVER)

    def on_leave(event):
        button.config(bg=BUTTON)

    button.bind("<Enter>", on_enter)
    button.bind("<Leave>", on_leave)


# ─────────────────────────────────────────────
# START GAME
# ─────────────────────────────────────────────

def start_game():
    global player_name

    player_name = name_entry.get().strip()

    if player_name == "":
        messagebox.showwarning(
            "Missing Name",
            "Please enter your name first."
        )
        return

    start_story()


# ─────────────────────────────────────────────
# FIRST CHOICE
# ─────────────────────────────────────────────

def start_story():

    clear_screen()

    show_story(
        f"Hello, {player_name}! 👋\n\n"
        "Welcome to the Lost Treasure Adventure! 🗺️\n\n"
        "You reach a mysterious road and it splits into two ways.\n\n"
        "🌲 LEFT takes you into a creepy forest.\n"
        "🌉 RIGHT takes you to an old bridge."
    )

    create_choice(
        "Go Left — Creepy Forest",
        left_path,
        "🌲"
    )

    create_choice(
        "Go Right — Old Bridge",
        right_path,
        "🌉"
    )


# ─────────────────────────────────────────────
# LEFT PATH
# ─────────────────────────────────────────────

def left_path():

    clear_screen()

    show_story(
        "🌲 THE CREEPY FOREST\n\n"
        "You walk into the forest and hear a river nearby. 🌊\n\n"
        "The river looks pretty deep.\n"
        "How will you cross it?"
    )

    create_choice(
        "Swim across the river",
        swim,
        "🏊"
    )

    create_choice(
        "Walk around the river",
        walk_river,
        "🚶"
    )


# ─────────────────────────────────────────────
# SWIM
# ─────────────────────────────────────────────

def swim():

    game_over(
        "You jump into the river. 🌊\n\n"
        "Suddenly, an alligator attacks you! 🐊\n\n"
        "GAME OVER. 💀"
    )


# ─────────────────────────────────────────────
# WALK AROUND RIVER
# ─────────────────────────────────────────────

def walk_river():

    clear_screen()

    show_story(
        "You carefully walk around the river. 🌊\n\n"
        "Behind some trees, you discover a small hidden cave. 🪨\n\n"
        "The cave has two entrances:\n\n"
        "🔥 One has torches.\n"
        "🌑 The other is completely dark."
    )

    create_choice(
        "Enter the torch-lit tunnel",
        torches,
        "🔥"
    )

    create_choice(
        "Enter the dark tunnel",
        dark_tunnel,
        "🌑"
    )


# ─────────────────────────────────────────────
# TORCHES
# ─────────────────────────────────────────────

def torches():

    win_game(
        "You follow the glowing torches. 🔥\n\n"
        "Deep inside the cave, you discover a chest full of gold! 💰\n\n"
        "You found the treasure!\n\n"
        "YOU WIN! 🏆🎉"
    )


# ─────────────────────────────────────────────
# DARK TUNNEL
# ─────────────────────────────────────────────

def dark_tunnel():

    game_over(
        "You walk into the dark tunnel... 🌑\n\n"
        "Suddenly, you hear something growling behind you. 👹\n\n"
        "Maybe you shouldn't have gone in.\n\n"
        "You lost into the Hell.\n\n"
        "GAME OVER. 💀"
    )


# ─────────────────────────────────────────────
# RIGHT PATH
# ─────────────────────────────────────────────

def right_path():

    clear_screen()

    show_story(
        "🌉 THE OLD BRIDGE\n\n"
        "You reach an old wooden bridge over a huge canyon. 🏔️\n\n"
        "There's a mysterious stranger waiting on the other side. 🧔\n\n"
        "Do you trust him?"
    )

    create_choice(
        "Trust the stranger",
        trust_stranger,
        "🤝"
    )

    create_choice(
        "Go back",
        go_back,
        "↩️"
    )


# ─────────────────────────────────────────────
# GO BACK
# ─────────────────────────────────────────────

def go_back():

    game_over(
        "You decide to turn back. ↩️\n\n"
        "Suddenly, the bridge breaks! 💥\n\n"
        "You barely make it out alive.\n\n"
        "The treasure is gone.\n\n"
        "GAME OVER. 💀"
    )


# ─────────────────────────────────────────────
# TRUST STRANGER
# ─────────────────────────────────────────────

def trust_stranger():

    clear_screen()

    show_story(
        "The stranger smiles. 🤝\n\n"
        "He shows you a secret entrance inside the mountain. ⛰️\n\n"
        "You walk inside and discover three strange doors. 🚪\n\n"
        "👑 One has a CROWN.\n"
        "⚔️ One has a SWORD.\n"
        "👁️ One has an EYE."
    )

    create_choice(
        "Open the Crown door",
        crown_door,
        "👑"
    )

    create_choice(
        "Open the Sword door",
        sword_door,
        "⚔️"
    )

    create_choice(
        "Open the Eye door",
        eye_door,
        "👁️"
    )


# ─────────────────────────────────────────────
# CROWN
# ─────────────────────────────────────────────

def crown_door():

    win_game(
        "You open the crown door. 👑\n\n"
        "Inside, you find a room packed with gold and diamonds! 💰💎\n\n"
        "You found the Lost Treasure!\n\n"
        "YOU WIN! 🏆🎉"
    )


# ─────────────────────────────────────────────
# SWORD
# ─────────────────────────────────────────────

def sword_door():

    win_game(
        "You open the sword door. ⚔️\n\n"
        "Inside is an ancient library filled with lost knowledge. 📚\n\n"
        "Turns out the real treasure was knowledge all along! 🧠\n\n"
        "YOU WIN! 🏆🎉"
    )


# ─────────────────────────────────────────────
# EYE
# ─────────────────────────────────────────────

def eye_door():

    game_over(
        "You open the eye door... 👁️\n\n"
        "Two glowing eyes appear in the darkness. 😨\n\n"
        "Oh no!\n"
        "You just woke up the Guardian! 👹\n\n"
        "GAME OVER. 💀"
    )


# ─────────────────────────────────────────────
# GAME OVER
# ─────────────────────────────────────────────

def game_over(message):

    clear_screen()

    result_label = tk.Label(
        content_frame,
        text="GAME OVER 💀",
        font=("Segoe UI", 28, "bold"),
        fg=RED,
        bg=PANEL
    )

    result_label.pack(pady=(30, 25))

    story = tk.Label(
        content_frame,
        text=message,
        font=("Segoe UI", 14),
        fg=TEXT,
        bg=PANEL,
        justify="center",
        wraplength=700
    )

    story.pack(pady=20)

    create_choice(
        "Play Again",
        start_story,
        "🔄"
    )


# ─────────────────────────────────────────────
# WIN SCREEN
# ─────────────────────────────────────────────

def win_game(message):

    clear_screen()

    result_label = tk.Label(
        content_frame,
        text="YOU WIN! 🏆",
        font=("Segoe UI", 30, "bold"),
        fg=GREEN,
        bg=PANEL
    )

    result_label.pack(pady=(30, 25))

    story = tk.Label(
        content_frame,
        text=message,
        font=("Segoe UI", 14),
        fg=TEXT,
        bg=PANEL,
        justify="center",
        wraplength=700
    )

    story.pack(pady=20)

    create_choice(
        "Play Again",
        start_story,
        "🔄"
    )


# ─────────────────────────────────────────────
# HEADER
# ─────────────────────────────────────────────

title_label = tk.Label(
    root,
    text="🗺️ LOST TREASURE",
    font=("Segoe UI", 26, "bold"),
    fg=GOLD,
    bg=BG
)

title_label.pack(pady=(20, 5))


subtitle_label = tk.Label(
    root,
    text="An Interactive Adventure",
    font=("Segoe UI", 11),
    fg=MUTED,
    bg=BG
)

subtitle_label.pack()


# ─────────────────────────────────────────────
# NAME SCREEN
# ─────────────────────────────────────────────

name_frame = tk.Frame(
    root,
    bg=PANEL,
    padx=40,
    pady=35
)

name_frame.pack(pady=50)


name_title = tk.Label(
    name_frame,
    text="Enter Your Name",
    font=("Segoe UI", 20, "bold"),
    fg=TEXT,
    bg=PANEL
)

name_title.pack(pady=(0, 20))


name_entry = tk.Entry(
    name_frame,
    font=("Segoe UI", 14),
    width=30,
    justify="center",
    bg="#252d3a",
    fg=TEXT,
    insertbackground=TEXT,
    relief="flat"
)

name_entry.pack(ipady=10, pady=10)


start_button = tk.Button(
    name_frame,
    text="START ADVENTURE 🚀",
    command=start_game,
    font=("Segoe UI", 12, "bold"),
    bg=GOLD,
    fg="#10131a",
    activebackground="#ffd95c",
    activeforeground="#10131a",
    relief="flat",
    cursor="hand2",
    padx=25,
    pady=12
)

start_button.pack(pady=(15, 0))


# ─────────────────────────────────────────────
# STORY CONTENT
# ─────────────────────────────────────────────

content_frame = tk.Frame(
    root,
    bg=PANEL,
    padx=40,
    pady=30
)


story_label = tk.Label(
    content_frame,
    text="",
    font=("Segoe UI", 14),
    fg=TEXT,
    bg=PANEL,
    justify="center",
    wraplength=700
)

story_label.pack(pady=10)


# ─────────────────────────────────────────────
# RUN GAME
# ─────────────────────────────────────────────

root.mainloop()
