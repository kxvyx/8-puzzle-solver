import matplotlib.pyplot as plt
import numpy as np

def draw_puzzle(state, title, ax):
    # Represent 0 as an empty (white) tile
    grid = np.array(state).reshape(3, 3)
    ax.set_title(title, fontsize=14, pad=10)
    for i in range(3):
        for j in range(3):
            val = grid[i, j]
            color = 'white' if val == 0 else '#3498db'
            text_color = 'black' if val == 0 else 'white'
            rect = plt.Rectangle((j, 2-i), 1, 1, facecolor=color, edgecolor='black', lw=2)
            ax.add_patch(rect)
            if val != 0:
                ax.text(j + 0.5, 2-i + 0.5, str(val), va='center', ha='center', 
                        fontsize=20, fontweight='bold', color=text_color)
    ax.set_xlim(0, 3)
    ax.set_ylim(0, 3)
    ax.axis('off')

# States: 0 represents the blank tile
initial = [1, 2, 3, 4, 0, 5, 7, 8, 6]
goal = [1, 2, 3, 4, 5, 6, 7, 8, 0]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5))
draw_puzzle(initial, "Initial State", ax1)
draw_puzzle(goal, "Goal State", ax2)
plt.tight_layout()
plt.show()