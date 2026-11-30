# Tic-Tac-Toe AI (Minimax + Alpha-Beta Pruning)

An unbeatable Tic-Tac-Toe AI built using the **Minimax algorithm** with **Alpha-Beta pruning**. This project includes both the original modular Python engine (`game.py` and `ai.py`) and a fast, zero-dependency interactive web interface (`index.html`).



## Features

- **Three Difficulty Levels:**
  - **Easy (`d = 1`):** Looks 1 move ahead (great for casual play).
  - **Medium (`d = 3`):** Looks 3 moves ahead (blocks basic threats, winnable with traps).
  - **Hard (`d = 9`):** Explores the entire game tree—mathematically unbeatable.
- **Alpha-Beta Pruning Toggle:** Turn pruning `ON` or `OFF` mid-session to compare how many board positions the AI examines in real time.
- **Turn Order Switcher:** Choose whether **You (`X`)** or the **AI (`O`)** makes the opening move.
- **Live Scoreboard & Telemetry:** Tracks Wins, Draws, and Losses alongside the exact number of game-tree nodes evaluated per AI turn.
- **Offline Ready:** The web version runs natively in any browser with zero external libraries or server setup required.



## Project Structure

```text
tic-tac-toe-ai/
├── index.html   # Self-contained interactive web interface (HTML/CSS/JS)
├── game.py      # Core Python game rules, board state, and win/draw checks
├── ai.py        # Python Minimax algorithm with Alpha-Beta pruning
└── README.md    # Project documentation
```



## How to Run

### Option 1: Play in Your Web Browser (Recommended)
1. Download or clone this repository.
2. Double-click **`index.html`** to open it in Chrome, Safari, Edge, or Firefox.
3. Click any square to start playing immediately.

### Option 2: Use the Python Modules
If you are integrating `game.py` and `ai.py` into a Python CLI script:

```python
from game import create_board, make_move, check_winner
from ai import get_best_move

board = create_board()
# Make a human move at index 0
board = make_move(board, 0, "X")

# Get the AI's optimal move (depth=9 for unbeatable play)
ai_pos = get_best_move(board, player="O", depth=9, use_alpha_beta=True)
board = make_move(board, ai_pos, "O")
```



## How It Works

### 1. Minimax Algorithm
The AI simulates all possible future moves on a copied board before deciding where to play:
- **AI Win (`O`):** `+10 + depth` (rewards winning as fast as possible)
- **Human Win (`X`):** `-10 - depth` (delays losing as long as possible)
- **Draw / Depth Limit:** `0`

### 2. Alpha-Beta Pruning
Alpha-Beta pruning skips branches of the game tree that cannot possibly beat a move already found. On an empty board (`depth = 9`), pruning reduces the AI's search space by **~95%**:

| Configuration | Positions Examined (Opening Move) | Result vs. Optimal Play |
| :--- | :---: | :---: |
| **Plain Minimax (`Alpha-Beta: OFF`)** | 549,945 | Draw (Unbeatable) |
| **Minimax + Pruning (`Alpha-Beta: ON`)** | ~20,000 – 30,000 | Draw (Unbeatable) |


## License

This project is open-source and available for educational and personal use.
