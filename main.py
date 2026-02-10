
###   Conway's Game of Life implementation in Python using NumPy.
###   The Game of Life is a cellular automaton devised by the British mathematician John Horton Conway in 1970.
###   It consists of a grid of cells that can be in one of two states: alive (1) or dead (0). The state of each cell in the next generation is determined by the number of alive neighbors it has.
###   The rules are as follows:
###   1. Any live cell with fewer than two live neighbors dies (underpopulation).
###   2. Any live cell with two or three live neighbors lives on to the next generation.
###   3. Any live cell with more than three live neighbors dies (overpopulation).
###   4. Any dead cell with exactly three live neighbors becomes a live cell (reproduction).
###   This implementation initializes a grid of a specified size with random states and updates the grid according to the rules of the Game of Life. The `update` method computes the next generation of the grid based on the current state.
###   Author: Prosper AFFOUKOU, 2024-06-01
import numpy as np
import time
class Grid:
    def __init__(self, size):
        self.size = size
        self.grid = np.random.randint(0, 2, size=(size, size))

    def count_neighbours(self, i, j):
        return np.sum(self.grid[i-1:i+2, j-1:j+2]) - self.grid[i, j]

    def update(self):
        new_grid = np.zeros_like(self.grid)
        for i in range(self.size):
            for j in range(self.size):
                neighbours = self.count_neighbours(i, j)
                if self.grid[i, j] == 1 and neighbours in [2, 3]:
                    new_grid[i, j] = 1
                elif self.grid[i, j] == 0 and neighbours == 3:
                    new_grid[i, j] = 1
                else:
                    new_grid[i, j] = 0
        self.grid = new_grid
        return self.grid



