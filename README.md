# Word Search Generator & AI Solver

A Python desktop application that dynamically generates $10 \times 10$ Word Search puzzles, solves them using a directional **Depth-First Search (DFS)** algorithm, and visualizes the solution in an interactive **Pygame** graphical interface.

---

## Features

- **Random Puzzle Generation:** Places target words (`LION`, `TIGER`, `WOLF`, `BEAR`, `ZEBRA`) across 8 possible orientations (horizontal, vertical, and all 4 diagonals—both forward and backward) with overlap validation, then fills remaining cells with random uppercase letters.
- **Directional DFS Solver:** Searches the grid using an explicit stack (`open_list`) that locks onto valid `(dx, dy)` movement vectors after matching the first two characters of a target word, returning the exact coordinate path.
- **Interactive Pygame GUI:**
  - Displays the $10 \times 10$ letter matrix alongside a color-coded target word list.
  - **Solve Button:** Runs DFS across all target words and highlights each discovered word path on the grid in its assigned color.
  - **Restart Button:** Generates a brand-new randomized puzzle grid and resets highlights.

---

## How It Works

| Component | Description |
| :--- | :--- |
| `make_grid` / `place_word` / `fill_grid` | Builds a $10 \times 10$ 2D list, attempts up to 100 random placements per word along 8 direction vectors, and populates empty cells with random letters (`A–Z`). |
| `dfs(grid, word)` | Scans for `word[0]`, checks adjacent cells in `DIRECTIONS` for `word[1]`, and pushes `(row, col, index, path, dx, dy)` onto a stack to trace straight-line paths until `index == len(word) - 1`. |
| `draw_grid` | Renders the Pygame grid cells, letters, and color-coded highlights for solved word coordinates. |
| `run_gui` | Initializes the `800x600` Pygame window, loads decorative sprites, handles mouse click events for `Solve` and `Restart`, and runs the main render loop. |

---

## Getting Started

### Prerequisites
- **Python 3.x**
- **Pygame** library

### Installation & Setup

1. Install Pygame:
   ```bash
   pip install pygame
