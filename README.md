# Lights Out CLI Game (EPR-04)

A command-line implementation of the Lights Out puzzle game built for the "Introduction to Programming" (EPR) course at Goethe University Frankfurt (Winter Semester 2026/27). It separates core board and game-rule logic from the interactive game loop, generates guaranteed-solvable 5x5 boards, validates player input without consuming moves on mistakes, and adds a 5-move limit alongside replay support.

**Date:** [20/11/2026]

## Table of contents

- [Overview](#overview)
  - [Functionality](#functionality)
  - [Screenshot](#screenshot)
- [Build process](#build-process)
  - [Built with](#built-with)
  - [What I learned](#what-i-learned)
  - [Continued development](#continued-development)

## Overview

### Functionality

- **Game logic module (`epr_04_lights_out_logic.py`):**
  - `createBoard(size=5)` builds a square `size x size` grid represented as a list of lists initialized to `0` (all lights off).
  - `toggleSquare(board, position)` and `toggle(board, postion)` flip a target cell and its valid orthogonal neighbors (up, down, left, right) on a deep copy of the board so the original state is never mutated.
  - `validatePostion(board, postion)` checks that both coordinates are strict integers within the board's row and column bounds.
  - `drawBoard(board)` prints the grid to the console with row/column index labels, rendering `1` (on) as `#` and `0` (off) as `.` with blank spacing lines.
  - `checkIfSolved(board)` verifies whether all lights on the board are `0`.
  - `generateStartingBoard(size=5, moves=5)` starts from an empty board and applies `moves` unique random toggles tracked in a `set`, guaranteeing a solvable puzzle and regenerating if the result ends up already solved.
- **Interactive game controller:**
  - Runs a 5x5 game with a `totalMoves` limit of `5`, displaying remaining moves after the first turn (`movesDone != 0`).
  - Accepts coordinates formatted as `x y` (two whitespace-separated integers) or `q` to quit mid-game; invalid formats and out-of-bounds inputs prompt again without counting as a move.
  - Handles all end states through dedicated output helpers: quitting early (`endGameByExit`), clearing all lights (`endGameByWinning`), and running out of moves (`endGameByNoMoreMoves`).
  - Prompts the player to start a new game using `y`/`n` via `inputReplay()` and `isValidReplay()`.

### Screenshot

![Project screenshot](screenshots/Screenshot%202026-12-24%20140722.png)

![Project screenshot](screenshots/Screenshot%202026-12-24%20140801.png)

## Build process

### Built with

- Python 3.1x (standard library only)
- `copy` (standard library)
- `random` (standard library)

### What I learned

- Separating pure game-state logic from terminal I/O and control loops across two modules for cleaner structure and reusability.
- Preventing unintended list aliasing and side effects when updating 2D grids by copying boards with `copy.deepcopy()` before toggling cells.
- Generating guaranteed-solvable Lights Out starting states by working backward from an all-off board using a `set` to ensure each random position is toggled at most once.
- Designing input-validation helpers (`isValidFormat`, `inputFormattedPosition`, `inputPosition`, `isValidReplay`) so bad inputs are caught gracefully without throwing exceptions or penalizing the player's move counter.
- Checking coordinate types strictly with `type(x) is int` to prevent booleans or non-integers from slipping through numeric bounds checks.

### Continued development

- Guard against empty user input (`""`) in `isValidFormat()` by checking `if not inputListFromString: return False` before indexing `inputListFromString[0]`, preventing an `IndexError`.
- Fix the retry loop in `inputPosition()` so entering `q` after an out-of-bounds coordinate exits cleanly instead of passing `False` into `validatePostion()`.
- Verify `isinstance(position, tuple) and len(position) == 2` inside `validatePostion()` before unpacking, and replace mutable default arguments (`board=[]`, `position=()`) with safer defaults or required parameters.
- Remove leftover debug `print()` statements from `toggle()` (which currently log during board generation as well) and `inputFormattedPosition()`.
- Replace the recursive regeneration in `generateStartingBoard()` with a `while` loop, add a configurable difficulty/board-size prompt, and optionally use `1 - value` inversion in `toggleSquare()`.
- Add comprehensive automated test cases (at least three per function) under `if __name__ == "__main__":` in both modules, align the replay option with localized input if needed, standardize function/variable names to PEP 8 `snake_case` (fixing typos like `validatePostion` and `postion`), and clean up extra quotes in docstrings.
