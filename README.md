# ⚔️ TIC TAC TOE — BATTLE ZONE

> **InternPe Python Internship | Task 2**  
> Built by **Bhavya** 🎮

---

## 📌 About the Project

A fully functional **Tic Tac Toe** game built using **Python** — runs entirely in the terminal with a custom ASCII banner, clean board display, and an unbeatable AI opponent powered by the **Minimax Algorithm**.

---

## ✨ Features

| Feature | Description |
|--------|-------------|
| 👥 Two Player Mode | Play against a friend on the same keyboard |
| 🤖 vs AI Mode | Face an unbeatable AI using Minimax |
| 🏆 Score Tracker | Scores saved across multiple rounds |
| 🎨 ASCII Banner | Custom styled TIC TAC TOE banner |
| ⚠️ Input Validation | Handles wrong inputs gracefully |
| 🧩 Modular Code | Clean functions, easy to read & extend |

---

## 🧠 How the AI Works

The AI uses the **Minimax Algorithm** — a recursive decision-making algorithm that:
- Simulates **every possible future move**
- Assigns a score to each outcome (win/loss/draw)
- Always picks the move with the **best score**

This makes the AI **unbeatable** — the best you can do against it is a draw!

---

## 🚀 How to Run

```bash
# Clone the repo
git clone https://github.com/yourusername/tic-tac-toe-battlezone.git

# Navigate to folder
cd tic-tac-toe-battlezone

# Run the game
python tictactoe.py
```

> Requires **Python 3.x** — no external libraries needed!

---

## 🎮 How to Play

```
     POSITION GUIDE          YOUR BOARD
   ┌───┬───┬───┐           ┌───┬───┬───┐
   │ 1 │ 2 │ 3 │           │ ✖ │   │   │
   ├───┼───┼───┤           ├───┼───┼───┤
   │ 4 │ 5 │ 6 │           │   │ ◉ │   │
   ├───┼───┼───┤           ├───┼───┼───┤
   │ 7 │ 8 │ 9 │           │   │   │ ✖ │
   └───┴───┴───┘           └───┴───┴───┘
```

- Enter a number **1–9** to place your mark
- **X always goes first**
- First to get **3 in a row** wins!

---

## 📁 Project Structure

```
tictactoe.py
│
├── create_board()       # Creates fresh 3x3 board
├── display_board()      # Renders board in terminal
├── check_winner()       # Scans 8 winning combos
├── is_board_full()      # Checks for draw
├── get_move()           # Handles player input
├── minimax()            # AI recursive algorithm
├── ai_move()            # AI picks best move
├── play_round()         # Controls one game round
├── show_menu()          # Displays game menu
└── main()               # Entry point
```

---

## 🛠️ Built With

- **Python 3**
- `os` module — screen clearing
- `time` module — AI thinking delay

---

## 📜 License

This project is open source and free to use.

---

⭐ **If you found this helpful, give it a star!**  
Made with ❤️ by Bhavya | InternPe Python Internship — Task 2
