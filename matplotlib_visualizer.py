from main import Grid
import matplotlib.pyplot as plt
import matplotlib.animation as animation

def run_matplotlib_simulation(size=50, steps=200, interval=200):
    game = Grid(size)

    fig, ax = plt.subplots()
    img = ax.imshow(game.grid, cmap="binary")

    def update(frame):
        new_grid = game.update()
        img.set_data(new_grid)
        return [img]

    ani = animation.FuncAnimation(fig, update, frames=steps, interval=interval, blit=True)
    plt.show()
    ani.save("game_of_life.gif", writer="pillow")

run_matplotlib_simulation()