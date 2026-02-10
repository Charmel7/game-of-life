from main import Grid
import time
def run_console_simulation(size=10, steps=20, delay=0.5):
    game = Grid(size)
    for step in range(steps):
        print(f"Generation {step+1}")

        for row in game.grid:
            print("".join("█" if cell else " " for cell in row))
        print("\n" + "-"*size)  # separator between generations
        time.sleep(delay)
        game.update()
#run_console_simulation(size=20, steps=50, delay=0.1)
