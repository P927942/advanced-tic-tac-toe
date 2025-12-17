# Advanced Tic-Tac-Toe Game (Python)

A command-line based Tic-Tac-Toe game built in Python using clean
object-oriented design principles.  
The project demonstrates core software engineering concepts such as
separation of concerns, state management, undo functionality using stacks,
and replay with persistent scoring.

---

## ✨ Features

- 🎮 Two-player Tic-Tac-Toe (X vs O)
- 🔄 Replay multiple rounds without restarting the program
- 📊 Persistent scoreboard across rounds
- ↩️ Undo last move using stack-based history
- 🤝 Clean turn management and input validation
- 🧱 Modular design with separation of game logic and UI
- ❌ Graceful handling of invalid inputs and edge cases

---

## 🏗️ Project Structure

# Advanced Tic-Tac-Toe Game (Python)

A command-line based Tic-Tac-Toe game built in Python using clean
object-oriented design principles.  
The project demonstrates core software engineering concepts such as
separation of concerns, state management, undo functionality using stacks,
and replay with persistent scoring.

---

## ✨ Features

- 🎮 Two-player Tic-Tac-Toe (X vs O)
- 🔄 Replay multiple rounds without restarting the program
- 📊 Persistent scoreboard across rounds
- ↩️ Undo last move using stack-based history
- 🤝 Clean turn management and input validation
- 🧱 Modular design with separation of game logic and UI
- ❌ Graceful handling of invalid inputs and edge cases

---

## 🏗️ Project Structure

advanced-tic-tac-toe/
│
├── game.py # Core game logic (OOP, state management)
├── main.py # Command-line interface (user interaction)
└── README.md # Project documentation


---

## 🧠 Design Overview

### 1. Object-Oriented Design
- The `TicTacToe` class encapsulates:
  - Game board
  - Current player
  - Move history (for undo)
  - Scoreboard

This improves maintainability, scalability, and readability.

---

### 2. Separation of Concerns
- `game.py` contains **only game logic**
- `main.py` handles **user input and output**

This allows the logic to be reused later for GUI or web applications.

---

### 3. Undo Feature (Stack-Based)
- Each move is stored as `(row, col, player)` in a stack
- Undo removes the most recent move (LIFO)
- Player turn is restored correctly

---

### 4. Game State Management
- Win detection (rows, columns, diagonals)
- Draw detection (board fully filled)
- Board reset without resetting the score

---

## ▶️ How to Run

### Requirements
- Python 3.x

### Steps
```bash
git clone https://github.com/P927942/advanced-tic-tac-toe.git
cd advanced-tic-tac-toe
python main.py

How to Play

Enter numbers 1–9 to place your move

Enter u to undo the last move

Enter exit to quit the game

After each round, choose whether to replay

1 | 2 | 3
---------
4 | 5 | 6
---------
7 | 8 | 9


Built as part of SDE internship preparation to demonstrate
problem-solving, clean code practices, and software design fundamentals