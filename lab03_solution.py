"""
Лабораторна робота 03 - Анімація (Варіант №4)
Студент №4: Еліпс, що обертається навколо власного центру.
Збереження у форматі GIF за допомогою PillowWriter.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib import animation
import os


def main():
    fig, ax = plt.subplots(figsize=(6, 6))
    fig.set_dpi(100)

    ax.set_xlim(-4, 4)
    ax.set_ylim(-4, 4)
    ax.set_aspect('equal')
    ax.set_xlabel('x')
    ax.set_ylabel('y')
    ax.set_title('Ellipse rotating around its center (Variant #4)')
    ax.grid(True)
    ax.legend(handles=[
        plt.Line2D([0], [0], color='steelblue', lw=4, label='Rotating ellipse')
    ])

    # Створення еліпса в центрі (0, 0) з шириною=3 та висотою=1
    ellipse = mpatches.Ellipse((0, 0), width=3, height=1, angle=0,
                                fc='steelblue', ec='navy', lw=2, alpha=0.7)

    def init():
        ax.add_patch(ellipse)
        return ellipse,

    def animate(i):
        ellipse.angle = i  # Обертання на 1 градус за кадр
        return ellipse,

    anim = animation.FuncAnimation(fig, animate,
                                   init_func=init,
                                   frames=360,
                                   interval=20,
                                   blit=True)

    # Збереження у форматі GIF
    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lab03_ellipse_rotation.gif')
    anim.save(output_path, writer='pillow', fps=30)
    print(f'Анімацію збережено у {output_path}')

    plt.show()


if __name__ == '__main__':
    main()
