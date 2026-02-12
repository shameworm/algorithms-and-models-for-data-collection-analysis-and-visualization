"""
Лабораторна робота 02 - Візуалізація векторних та тензорних полів (Варіант №4)
Студент №4: Скалярне поле + градієнт, 2D векторне поле, 3D векторне поле, тензорне поле.
"""

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib import cm
import sys
import os

# Додаємо поточну директорію до шляху для glyph_visualization_lib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def task1_scalar_field_gradient():
    """Завдання 1: Скалярне поле u(x,y) = xy^2 - sqrt(x^3*y), x,y з [0,8]. Візуалізація градієнта."""
    n = 256
    x = np.linspace(0.01, 8, n)
    y = np.linspace(0.01, 8, n)
    X, Y = np.meshgrid(x, y)

    # Скалярне поле: u(x,y) = x*y^2 - sqrt(x^3 * y)
    U = X * Y ** 2 - np.sqrt(X ** 3 * Y)

    # --- Візуалізація скалярного поля ---
    fig, axes = plt.subplots(1, 2, figsize=(16, 6))

    # Pcolormesh
    ax1 = axes[0]
    pcm = ax1.pcolormesh(X, Y, U, cmap='viridis', shading='auto')
    fig.colorbar(pcm, ax=ax1, label='u(x, y)')
    ax1.set_xlabel('x')
    ax1.set_ylabel('y')
    ax1.set_title(r'Scalar field $u(x,y) = xy^2 - \sqrt{x^3 y}$')
    ax1.grid(True, alpha=0.3)

    # --- Візуалізація градієнта ---
    # Обчислення градієнта чисельно
    du_dy, du_dx = np.gradient(U, y, x)

    # Підвибірка для quiver
    step = 12
    ax2 = axes[1]
    ax2.pcolormesh(X, Y, U, cmap='viridis', shading='auto', alpha=0.5)
    ax2.quiver(X[::step, ::step], Y[::step, ::step],
               du_dx[::step, ::step], du_dy[::step, ::step],
               color='red', scale=500, label='Gradient')
    ax2.set_xlabel('x')
    ax2.set_ylabel('y')
    ax2.set_title(r'Gradient of $u(x,y)$')
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()


def task2_plane_vector_field():
    """Завдання 2: 2D векторне поле F = (x^3, -y^3), x,y з [-8,8].
    Візуалізація за допомогою quiver, streamplot та ручного інтегрування Ейлера."""

    # --- Графік quiver ---
    n_quiver = 20
    x_q = np.linspace(-8, 8, n_quiver)
    y_q = np.linspace(-8, 8, n_quiver)
    Xq, Yq = np.meshgrid(x_q, y_q)
    Uq = Xq ** 3
    Vq = -Yq ** 3

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    ax1 = axes[0]
    ax1.quiver(Xq, Yq, Uq, Vq, color='blue')
    ax1.set_xlabel('x')
    ax1.set_ylabel('y')
    ax1.set_title(r'Quiver: $\mathbf{F} = (x^3, -y^3)$')
    ax1.grid(True)
    from matplotlib.lines import Line2D
    ax1.legend(handles=[Line2D([0], [0], color='blue', lw=2, label=r'$\mathbf{F}=(x^3, -y^3)$')])

    # --- Графік streamplot ---
    n_stream = 100
    x_s = np.linspace(-8, 8, n_stream)
    y_s = np.linspace(-8, 8, n_stream)
    Xs, Ys = np.meshgrid(x_s, y_s)
    Us = Xs ** 3
    Vs = -Ys ** 3

    ax2 = axes[1]
    ax2.streamplot(Xs, Ys, Us, Vs, color='green', density=1.5)
    ax2.set_xlabel('x')
    ax2.set_ylabel('y')
    ax2.set_title(r'Streamplot: $\mathbf{F} = (x^3, -y^3)$')
    ax2.grid(True)
    ax2.legend(handles=[Line2D([0], [0], color='green', lw=2, label='Stream lines')])

    # --- Ручні лінії течії (інтегрування Ейлера, Лістинг 3.3) ---
    def u_func(x, y):
        return x ** 3

    def v_func(x, y):
        return -y ** 3

    def create_stream_line(x0, y0, u, v, t0=0, t1=0.05, dt=0.0001):
        """Створення лінії течії методом Ейлера."""
        t = np.arange(t0, t1, dt)
        xx_new = np.zeros_like(t)
        yy_new = np.zeros_like(t)
        xx_new[0] = x0
        yy_new[0] = y0

        for i in range(1, t.size):
            xx_new[i] = x0 + u(x0, y0) * dt
            yy_new[i] = y0 + v(x0, y0) * dt
            x0, y0 = xx_new[i], yy_new[i]
            # Зупинка, якщо виходимо за межі
            if abs(x0) > 10 or abs(y0) > 10:
                return xx_new[:i], yy_new[:i]

        return xx_new, yy_new

    ax3 = axes[2]
    starts = np.linspace(-7, 7, 12)
    for s in starts:
        x1, y1 = create_stream_line(s, 1.0, u_func, v_func)
        ax3.plot(x1, y1, 'r-', linewidth=0.8)
        x1, y1 = create_stream_line(s, -1.0, u_func, v_func)
        ax3.plot(x1, y1, 'r-', linewidth=0.8)
        x1, y1 = create_stream_line(1.0, s, u_func, v_func)
        ax3.plot(x1, y1, 'r-', linewidth=0.8)
        x1, y1 = create_stream_line(-1.0, s, u_func, v_func)
        ax3.plot(x1, y1, 'r-', linewidth=0.8)

    ax3.set_xlim(-8, 8)
    ax3.set_ylim(-8, 8)
    ax3.set_xlabel('x')
    ax3.set_ylabel('y')
    ax3.set_title(r'Euler integration: $\mathbf{F} = (x^3, -y^3)$')
    ax3.grid(True)
    ax3.legend(handles=[Line2D([0], [0], color='red', lw=2, label='Euler stream lines')])

    plt.tight_layout()
    plt.show()


def task3_3d_vector_field():
    """Завдання 3: 3D векторне поле F = (x^2, y^2, z^2) / (x^3+y^3+z^3), x,y,z з [-7,7]."""
    n = 6
    x = np.linspace(-7, 7, n)
    y = np.linspace(-7, 7, n)
    z = np.linspace(-7, 7, n)
    X, Y, Z = np.meshgrid(x, y, z)

    denom = X ** 3 + Y ** 3 + Z ** 3
    # Уникаємо ділення на нуль
    denom = np.where(np.abs(denom) < 1e-10, np.nan, denom)

    U = X ** 2 / denom
    V = Y ** 2 / denom
    W = Z ** 2 / denom

    # Замінюємо NaN на 0 для побудови графіка
    U = np.nan_to_num(U, nan=0.0)
    V = np.nan_to_num(V, nan=0.0)
    W = np.nan_to_num(W, nan=0.0)

    fig = plt.figure(figsize=(10, 8))
    ax = fig.add_subplot(111, projection='3d')

    ax.quiver(X, Y, Z, U, V, W, length=2, normalize=True, color='blue', alpha=0.6)

    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_title(r'3D Vector Field: $\mathbf{F} = \frac{(x^2, y^2, z^2)}{x^3+y^3+z^3}$' + '\n(Variant #4)')

    from matplotlib.lines import Line2D
    legend_element = [Line2D([0], [0], color='blue', lw=2,
                             label=r'$\mathbf{F} = \frac{(x^2,y^2,z^2)}{x^3+y^3+z^3}$')]
    ax.legend(handles=legend_element)

    plt.tight_layout()
    plt.show()


def task4_tensor_field():
    """Завдання 4: Візуалізація тензорного поля за допомогою glyph_visualization_lib.
    T — симетричний тензор 3x3 з sin/cos складовими, x,y,z з [-2,2].
    Візуалізація еліпсоїдами, кубоїдами, циліндрами та суперквадриками."""
    import glyph_visualization_lib as gvl

    n_points = 5
    x = np.linspace(-2, 2, n_points, dtype=float)
    y = np.linspace(-2, 2, n_points, dtype=float)
    z = np.linspace(-2, 2, n_points, dtype=float)

    X, Y, Z = np.meshgrid(x, y, z)

    # Побудова симетричного тензорного поля
    denom = X ** 2 + Y ** 2 + Z ** 2
    # Уникаємо ділення на нуль у початку координат
    denom = np.where(denom == 0, 1e-10, denom)

    # T[0,0] = sin(x+y)/(x^2+y^2+z^2), T[0,1]=x, T[0,2]=y
    # T[1,0] = x, T[1,1] = cos(y+z)/(x^2+y^2+z^2), T[1,2]=z
    # T[2,0] = y, T[2,1] = z, T[2,2] = cos(x+z)/(x^2+y^2+z^2)
    stress_tensor = np.array([
        [np.sin(X + Y) / denom, X, Y],
        [X, np.cos(Y + Z) / denom, Z],
        [Y, Z, np.cos(X + Z) / denom]
    ])

    vm_stress = gvl.get_von_Mises_stress(stress_tensor)
    limits = [np.min(vm_stress), np.max(vm_stress)]

    glyph_radius = 0.3
    colormap = plt.get_cmap('rainbow', 120)

    # Типи гліфів: 0=кубоїд, 1=циліндр, 2=еліпсоїд, 3=суперквадрик
    glyph_configs = [
        (2, 0, 'Ellipsoid'),
        (0, 0, 'Cuboid'),
        (1, 0, 'Cylinder'),
        (3, 2, 'Superquadric (Kindlmann modified)'),
    ]

    for glyph_type, sq_option, glyph_name in glyph_configs:
        fig = plt.figure(figsize=(10, 8))
        ax = fig.add_subplot(111, projection='3d')

        for i in range(x.size):
            for j in range(y.size):
                for k in range(z.size):
                    center = [x[i], y[j], z[k]]
                    data = stress_tensor[:, :, i, j, k]
                    color = colormap(
                        gvl.get_colormap_ratio_on_stress(vm_stress[i, j, k], limits)
                    )[:3]
                    try:
                        x_g, y_g, z_g = gvl.get_glyph_data(
                            center, data, limits,
                            glyph_points=8,
                            glyph_radius=glyph_radius,
                            glyph_type=glyph_type,
                            superquadrics_option=sq_option
                        )
                        ax.plot_surface(x_g, y_g, z_g, color=color, alpha=0.6)
                    except Exception:
                        pass

        ax.set_xlabel('X')
        ax.set_ylabel('Y')
        ax.set_zlabel('Z')
        ax.set_title(f'Task 4: Tensor Field - {glyph_name} glyphs (Variant #4)')

        from matplotlib.lines import Line2D
        legend_element = [Line2D([0], [0], color='purple', lw=4, label=f'{glyph_name}')]
        ax.legend(handles=legend_element)

        plt.tight_layout()
        plt.show()


if __name__ == '__main__':
    task1_scalar_field_gradient()
    task2_plane_vector_field()
    task3_3d_vector_field()
    task4_tensor_field()
