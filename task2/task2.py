import random
import matplotlib.pyplot as plt # pip install matplotlib
from matplotlib.colors import ListedColormap


def count_alive_neighbors(matrix, row, col):
    """This function counts the number of alive neighbors around the cell"""

    count = 0
    for i in range(-1, 2):
        for j in range(-1, 2):
            if i == 0 and j == 0: # skip current cell
                continue
            if 0 <= row + i < len(matrix) and 0 <= col + j < len(matrix[0]):
                count += matrix[row + i][col + j]
    return count

def rules(curr_cell, ncount):
    if curr_cell == 1:
        if ncount == 2 or ncount == 3: # remains alive
            return 1
        elif ncount <= 1: # dies from "loneliness"
            return 0
        else: # dies from overpopulation
            return 0
    else:
        if ncount == 3: # becomes alive
            return 1
        else: # remains dead
            return 0

def one_step(matrix):
    """This function compute one iteration"""

    rows = len(matrix)
    cols = len(matrix[0])
    new_matrix = [[0] * cols for _ in range(rows)]

    for i in range(rows):
        for j in range(cols):
            ncount = count_alive_neighbors(matrix, i, j)
            new_matrix[i][j] = rules(matrix[i][j], ncount)
    return new_matrix


def run_steps(matrix, steps):
    for i in range(steps):
        matrix = one_step(matrix)
        visualize_matrix(matrix, i, res = True) # visualize matrix on each step of iterations
    return matrix

def visualize_matrix(binary_matrix, i, res):

    cmap = ListedColormap(['#d9d9d9', '#216e39'])  # dead=light gray, alive=green

    fig, ax = plt.subplots(figsize=(8, 8))
    ax.imshow(binary_matrix, cmap=cmap, interpolation='nearest', vmin=0, vmax=1)
    ax.set_aspect('equal')

    if not res:
        plt.title("Generated matrix")
    else:
        plt.title(f"Matrix of {i + 1} step:")

    # minor ticks on cell boundaries
    ax.set_xticks([x - 0.5 for x in range(len(binary_matrix) + 1)], minor=True)
    ax.set_yticks([x - 0.5 for x in range(len(binary_matrix[0]) + 1)], minor=True)

    # white grid between cells
    ax.grid(which='minor', color='white', linestyle='-', linewidth=2)

    # hide major ticks and labels
    ax.set_xticks([])
    ax.set_yticks([])
    plt.show()

def main():
    rows, col = 26, 26
    steps = 20
    binary_matrix = [[random.randint(0, 1) for _ in range(rows)] for _ in range(col)] # generating matrix
    visualize_matrix(binary_matrix, i = 0, res = False) # visualize generated matrix

    print("\nGenerated matrix:\n")
    for i in range(rows):
        for j in range(col):
            print(binary_matrix[i][j], end=' ')
        print()

    result_matrix = run_steps(binary_matrix, steps)

    print(f"\nAfter {steps} steps:\n")
    for i in range(rows):
        for j in range(col):
            print(result_matrix[i][j], end=' ')
        print()


if __name__ == '__main__':
    main()