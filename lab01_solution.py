"""
Лабораторна робота 01 - Графіки Matplotlib (Варіант №4)
Студент №4: 5 графіків з підписами осей, сіткою та легендою.
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib import cm


def task1_function_graph():
    """Завдання 1: Побудова графіків функцій y та z на 2D площині."""
    x = np.linspace(-2, 2, 500)

    # y = 7*sin(pi*x) - cos(3*pi*x)*sin(pi*x)
    y = 7 * np.sin(np.pi * x) - np.cos(3 * np.pi * x) * np.sin(np.pi * x)

    # z — кусково-задана функція
    z = np.where(
        x <= 0,
        np.sqrt(1 + np.abs(x)) / (2 + np.abs(x)),
        (1 + x) / (2 + np.cos(x) ** 3)
    )

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(x, y, 'b-', linewidth=2, label='y(x)')
    ax.plot(x, z, 'r-', linewidth=2, label='z(x)')

    ax.set_xlabel('x')
    ax.set_ylabel('y, z')
    ax.set_title('Task 1: Function Graphs (Variant #4)')
    ax.legend()
    ax.grid(True)

    # Виведення формул на графіку
    ax.text(0.02, 0.98,
            r'$y = 7\sin(\pi x) - \cos(3\pi x)\sin(\pi x)$',
            transform=ax.transAxes, fontsize=10, verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8))
    ax.text(0.02, 0.88,
            r'$z = \frac{\sqrt{1+|x|}}{2+|x|},\ x \leq 0$'
            '\n'
            r'$z = \frac{1+x}{2+\cos^3(x)},\ x > 0$',
            transform=ax.transAxes, fontsize=10, verticalalignment='top',
            bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8))

    plt.tight_layout()
    plt.show()


def task2_surface():
    """Завдання 2: 3D поверхня z = 5y*cos^2(x-5) - 5y^2*e^(y+1)."""
    x = np.linspace(-5, 15, 200)
    y = np.linspace(-3, 2, 200)
    X, Y = np.meshgrid(x, y)

    Z = 5 * Y * np.cos(X - 5) ** 2 - 5 * Y ** 2 * np.exp(Y + 1)

    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_subplot(111, projection='3d')

    surf = ax.plot_surface(X, Y, Z, cmap=cm.coolwarm, linewidth=0, antialiased=True, alpha=0.9)

    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_title(r'Task 2: Surface $z = 5y\cos^2(x-5) - 5y^2 e^{y+1}$ (Variant #4)')
    fig.colorbar(surf, shrink=0.5, aspect=10, label='z value')

    # Обхідний спосіб для легенди на 3D поверхні
    from matplotlib.lines import Line2D
    legend_element = [Line2D([0], [0], color='steelblue', lw=4, label=r'$z = 5y\cos^2(x-5) - 5y^2 e^{y+1}$')]
    ax.legend(handles=legend_element, loc='upper left')

    plt.tight_layout()
    plt.show()


def task3_polar_parametric():
    """Завдання 3: Параметрична крива (крива Аньєзі) x=t, y=a^3/(t^2+a^2)."""
    a = 2.0
    t = np.linspace(-10, 10, 1000)

    x = t
    y = a ** 3 / (t ** 2 + a ** 2)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

    # Графік у декартових координатах
    ax1.plot(x, y, 'g-', linewidth=2, label=f'Agnesi curve (a={a})')
    ax1.set_xlabel('x = t')
    ax1.set_ylabel(r'$y = \frac{a^3}{t^2 + a^2}$')
    ax1.set_title('Task 3: Witch of Agnesi (Cartesian)')
    ax1.legend()
    ax1.grid(True)
    ax1.text(0.02, 0.95,
             r'$x = t,\ y = \frac{a^3}{t^2 + a^2}$' + f'\na = {a}',
             transform=ax1.transAxes, fontsize=10, verticalalignment='top',
             bbox=dict(boxstyle='round', facecolor='lightyellow', alpha=0.8))

    # Полярний графік: перетворення (x, y) у полярні координати (r, theta)
    r = np.sqrt(x ** 2 + y ** 2)
    theta = np.arctan2(y, x)

    # Сортування за theta для чистішого полярного графіка
    sort_idx = np.argsort(theta)
    theta_sorted = theta[sort_idx]
    r_sorted = r[sort_idx]

    ax2 = plt.subplot(122, projection='polar')
    ax2.plot(theta_sorted, r_sorted, 'm-', linewidth=2, label=f'Agnesi curve (a={a})')
    ax2.set_title('Task 3: Witch of Agnesi (Polar)', pad=20)
    ax2.legend(loc='lower right')
    ax2.grid(True)

    plt.tight_layout()
    plt.show()


def task4_second_order_surface():
    """Завдання 4: Конус x^2/a^2 + y^2/b^2 - z^2/c^2 = 0."""
    a, b, c = 2.0, 3.0, 4.0

    # Параметрична форма конуса: x = a*z/c*cos(u), y = b*z/c*sin(u), z = z
    u = np.linspace(0, 2 * np.pi, 100)
    z_lin = np.linspace(-5, 5, 100)
    U, Z = np.meshgrid(u, z_lin)

    X = a * Z / c * np.cos(U)
    Y = b * Z / c * np.sin(U)

    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_subplot(111, projection='3d')

    ax.plot_surface(X, Y, Z, cmap=cm.viridis, alpha=0.8, linewidth=0, antialiased=True)

    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_title(r'Task 4: Cone $\frac{x^2}{a^2} + \frac{y^2}{b^2} - \frac{z^2}{c^2} = 0$' +
                 f'\n(a={a}, b={b}, c={c})')

    from matplotlib.lines import Line2D
    legend_element = [Line2D([0], [0], color='green', lw=4,
                             label=r'$\frac{x^2}{a^2}+\frac{y^2}{b^2}-\frac{z^2}{c^2}=0$')]
    ax.legend(handles=legend_element, loc='upper left')

    plt.tight_layout()
    plt.show()


def task5_bar_chart():
    """Завдання 5: Стовпчикова діаграма — світове сільськогосподарське виробництво."""
    years = [1900, 1913, 1929, 1938, 1950, 1960, 1970, 1980, 1990, 2000]
    countries = ['USA', 'Germany', 'France', 'Italy', 'USSR']
    data = {
        'USA':     [43, 56, 69, 76.5, 93.5, 105, 128.5, 146, 157.5, 175],
        'Germany': [16, 19, 20, 21.5, 23, 29, 37, 40.5, 46.5, 52.5],
        'France':  [21.5, 22, 22.5, 23, 23.5, 29.5, 47, 53, 65, 76.5],
        'Italy':   [13.5, 14.5, 16, 17, 18.5, 30.5, 42, 44.5, 49, 56],
        'USSR':    [37, 50.5, 58.8, 63, 75, 81.5, 87.5, 98, 120, 100],
    }
    colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd']

    # --- 2D стовпчикова діаграма ---
    fig, ax = plt.subplots(figsize=(14, 7))
    n_countries = len(countries)
    n_years = len(years)
    bar_width = 0.15
    index = np.arange(n_years)

    for i, country in enumerate(countries):
        ax.bar(index + i * bar_width, data[country], bar_width,
               label=country, color=colors[i], alpha=0.85)

    ax.set_xlabel('Year')
    ax.set_ylabel('Added value (billion dollars, 2000 prices)')
    ax.set_title('Task 5: Global Agricultural Production (2D Bar Chart)')
    ax.set_xticks(index + bar_width * (n_countries - 1) / 2)
    ax.set_xticklabels([str(y) for y in years], rotation=45)
    ax.legend()
    ax.grid(True, axis='y', alpha=0.3)

    plt.tight_layout()
    plt.show()

    # --- 3D стовпчикова діаграма ---
    fig = plt.figure(figsize=(14, 8))
    ax = fig.add_subplot(111, projection='3d')

    for i, country in enumerate(countries):
        xs = np.arange(n_years)
        ys = data[country]
        ax.bar(xs, ys, zs=i, zdir='y', width=0.6, alpha=0.8, color=colors[i], label=country)

    ax.set_xlabel('Year')
    ax.set_ylabel('Country')
    ax.set_zlabel('Added value (billion $)')
    ax.set_title('Task 5: Global Agricultural Production (3D Bar Chart)')
    ax.set_xticks(np.arange(n_years))
    ax.set_xticklabels([str(y) for y in years], rotation=45, fontsize=7)
    ax.set_yticks(np.arange(n_countries))
    ax.set_yticklabels(countries)
    ax.legend(loc='upper left')

    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    task1_function_graph()
    task2_surface()
    task3_polar_parametric()
    task4_second_order_surface()
    task5_bar_chart()
