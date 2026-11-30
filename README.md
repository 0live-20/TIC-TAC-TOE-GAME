# Tic-Tac-Toe AI (Minimax)

An AI player for Tic-Tac-Toe that uses the **minimax** algorithm with a depth limit and **alpha-beta pruning**. You can play against it in the terminal (Python) or in the browser.

**Course:** DSA 2020, Introduction to Artificial Intelligence
**Lecturer:** Dr. Edward Ombui
**Project:** 3 (AI Player for Tic-Tac-Toe or Simplified Bao Game)

## Play online

[Play in your browser](https://0live-20.github.io/TIC-TAC-TOE-GAME/)

If the link does not load, make sure GitHub Pages is switched on (Settings, then Pages) and that the web page is named `index.html`.

## Features

- Human vs AI play with input validation
- Three difficulty levels, set by how many moves the AI looks ahead
- Minimax search that plays perfectly on Hard (the AI cannot lose)
- Alpha-beta pruning, with experiments that measure how much faster it is
- Web version with animations and a live counter of positions examined

## Difficulty levels

| Level | Search depth | Behaviour |
|---|---|---|
| Easy | 1 | Takes an immediate win but does not see your reply |
| Medium | 3 | Blocks immediate threats but can miss deeper traps |
| Hard | 9 | Searches the whole game and never loses |

## How to run

### Terminal version
You need Python 3. The game itself uses no extra libraries.

```
python main.py
```

Choose a difficulty (1, 2 or 3), choose whether you go first, then type a cell number from 1 to 9:

```
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```

### Web version
Open `index.html` in any browser, or use the link above.

### Tests
Checks that the Hard AI never loses against a random player, and that two perfect AIs draw:

```
python test_ai.py
```

### Pruning experiments
Compares minimax and alpha-beta on nodes expanded and runtime. Install the charting library first:

```
pip install matplotlib
python experiments.py
```

Results are saved in the `results/` folder (`results.csv` and two charts).

## Project structure

```
tictactoe-ai/
├── game.py          Board, win/draw detection, legal moves, making moves
├── ai.py            Minimax search and get_best_move(board, player, depth)
├── main.py          Terminal game loop, difficulty menu, replay
├── index.html       Browser version of the game
├── test_ai.py       Tests that the AI never loses
├── experiments.py   Minimax vs alpha-beta comparison
├── results/         CSV data and charts from the experiments
├── report/          Project report
└── README.md
```

## How the AI works

Minimax assumes both players play their best. The AI (the maximiser) tries all possible moves, then all your replies, and so on, and scores the end positions:

| Situation | Score |
|---|---|
| AI wins | 10 minus depth |
| You win | depth minus 10 |
| Draw, or depth limit reached | 0 |

Subtracting the depth makes the AI prefer quick wins and delay losses. The AI picks the move with the highest score. Alpha-beta pruning gives the same answer but skips branches that cannot change the result, so it examines far fewer positions.


## Results

**Optimal play.** On Hard (depth 9), the AI played 100 games against a
random player (50 as X and 50 as O). It won 90, drew 10 and lost none.
Two perfect AIs playing each other drew, which is the expected result
for Tic-Tac-Toe.

**Effect of alpha-beta pruning.** Minimax and alpha-beta returned identical
scores in every test, so pruning only changes speed. On the empty board:

| Depth | Minimax nodes | Alpha-beta nodes | Reduction | Minimax time (s) | Alpha-beta time (s) |
|---|---|---|---|---|---|
| 1 | 9 | 9 | 0.0% | 0.0000 | 0.0000 |
| 3 | 585 | 95 | 83.8% | 0.0017 | 0.0003 |
| 5 | 18,729 | 1,078 | 94.2% | 0.0484 | 0.0023 |
| 7 | 221,625 | 10,297 | 95.4% | 0.8222 | 0.0396 |
| 9 | 549,945 | 20,865 | 96.2% | 2.6679 | 0.1119 |

At depth 9, alpha-beta examined 96.2% fewer positions (about 26 times fewer)
and ran about 24 times faster (0.11 s instead of 2.67 s). The saving grows
with depth because deeper trees have more branches that can be cut. At depth 1
there is nothing to prune, so both algorithms examine the same 9 positions.

Full data: `results/results.csv`. Charts: `results/nodes_vs_depth.png` and
`results/time_vs_depth.png`. Analysis: see the report, Section 5.3.

## Demo videos

- [Hard: AI blocks the human](01_12_2026, 00_43_02 - Screen - Video Project 3.webm)
- [Medium: full game ending in a draw](01_12_2026, 00_54_46 - Screen - Video Project 3.webm)
- [Easy: AI beaten](01_12_2026, 01_01_37 - Screen - Video Project 5.webm)

## Team

| Member | Contribution |
|---|---|
| [Olive Faith Wahu] | Game rules, game loop and difficulty menu, web interface, demo games, tests |
| [Liam Nganga ] | Minimax and alpha-beta implementation, experiments and charts, minimax tree diagram |

## Report

The full report is in the `report/` folder: [].# TIC-TAC-TOE-GAME