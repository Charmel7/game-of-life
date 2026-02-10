# Conway's Game of Life

![Game of Life Animation](game_of_life.gif)

This project is an implementation of **Conway's Game of Life**, a cellular automaton devised by John Horton Conway in 1970.  
It uses Python and NumPy and Matplotlib to simulate the evolution of a grid of cells according to the classic rules of the Game of Life.

---

## Features
- Random initialization of a grid of cells (alive or dead).
- Update method that computes the next generation based on the rules:
  1. Any live cell with fewer than two live neighbors dies (underpopulation).
  2. Any live cell with two or three live neighbors survives.
  3. Any live cell with more than three live neighbors dies (overpopulation).
  4. Any dead cell with exactly three live neighbors becomes a live cell (reproduction).
- Multiple visualization modes:
  - **Console** (ASCII output).
  - **Matplotlib** (animated visualization).
- Example GIF included for quick preview.

---

## Project Structure
```
.
├── main.py                 
├── console_visualizer.py    
├── matplotlib_visualizer.py 
├── game_of_life.gif         
└── .gitignore
```

## Author
Prosper Affoukou  
Date: 2024-06-01
