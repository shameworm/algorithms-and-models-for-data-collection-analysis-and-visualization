"""
Лабораторна робота 05 - Візуалізація графів за допомогою NetworkX (Варіант №4)
Студент №4: Колір вузлів-директорій залежить від дати створення теки.
"""

import os
import networkx as nx
import matplotlib.pyplot as plt
import matplotlib.cm as cm
import matplotlib.colors as mcolors
from datetime import datetime


def get_creation_time(path):
    """
    Отримання часу створення файлу/директорії.
    На Linux використовується st_ctime (час зміни метаданих),
    на інших ОС — st_birthtime, якщо доступний.
    """
    stat = os.stat(path)
    try:
        return stat.st_birthtime
    except AttributeError:
        return stat.st_ctime


def build_directory_graph(root_path):
    """
    Побудова графа файлової системи.
    Вузли — файли та директорії, ребра — зв'язки батько->дитина.

    Повертає: граф, список директорій, список файлів, словник часів створення директорій.
    """
    G = nx.DiGraph()
    dirs = []
    files = []
    dir_times = {}

    root_path = os.path.abspath(root_path)
    root_name = os.path.basename(root_path)
    G.add_node(root_name)
    dirs.append(root_name)
    dir_times[root_name] = get_creation_time(root_path)

    for dirpath, dirnames, filenames in os.walk(root_path):
        parent_name = os.path.basename(dirpath)

        # Пропускаємо приховані директорії та __pycache__
        dirnames[:] = [d for d in dirnames if not d.startswith('.') and d != '__pycache__']

        for d in dirnames:
            full_path = os.path.join(dirpath, d)
            G.add_node(d)
            G.add_edge(parent_name, d)
            dirs.append(d)
            dir_times[d] = get_creation_time(full_path)

        for f in filenames:
            if f.startswith('.'):
                continue
            G.add_node(f)
            G.add_edge(parent_name, f)
            files.append(f)

    return G, dirs, files, dir_times


def visualize_graph(G, dirs, files, dir_times):
    """
    Візуалізація графа файлової системи у 4 різних розкладках.
    Колір директорій залежить від дати створення (colormap).
    Файли мають фіксований колір.
    """
    # Підготовка кольорів для директорій за датою створення
    if dir_times:
        times = list(dir_times.values())
        min_time = min(times)
        max_time = max(times)

        # Нормалізація часів для colormap
        if max_time > min_time:
            norm = mcolors.Normalize(vmin=min_time, vmax=max_time)
        else:
            norm = mcolors.Normalize(vmin=min_time - 1, vmax=max_time + 1)

        cmap = cm.plasma
        scalar_map = cm.ScalarMappable(norm=norm, cmap=cmap)
    else:
        norm = mcolors.Normalize(vmin=0, vmax=1)
        cmap = cm.plasma
        scalar_map = cm.ScalarMappable(norm=norm, cmap=cmap)

    # Призначення кольорів вузлам
    node_colors = []
    node_sizes = []
    for node in G.nodes():
        if node in dirs:
            t = dir_times.get(node, min(dir_times.values()) if dir_times else 0)
            node_colors.append(scalar_map.to_rgba(t))
            node_sizes.append(600)
        else:
            node_colors.append('lightgray')
            node_sizes.append(300)

    # Визначення 4 розкладок
    layouts = {
        'Kamada-Kawai': nx.kamada_kawai_layout,
        'Circular': nx.circular_layout,
        'Spectral': nx.spectral_layout,
        'Spring': nx.spring_layout,
    }

    fig, axes = plt.subplots(2, 2, figsize=(18, 14))
    axes = axes.flatten()

    for idx, (layout_name, layout_func) in enumerate(layouts.items()):
        ax = axes[idx]

        # Обчислення розкладки
        try:
            if layout_name == 'Spring':
                pos = layout_func(G, seed=4)
            else:
                pos = layout_func(G)
        except Exception:
            pos = nx.spring_layout(G, seed=4)

        # Малювання графа
        nx.draw_networkx_edges(G, pos, ax=ax, edge_color='gray',
                               alpha=0.5, arrows=True, arrowsize=10)
        nx.draw_networkx_nodes(G, pos, ax=ax, node_color=node_colors,
                               node_size=node_sizes, edgecolors='black', linewidths=0.5)
        nx.draw_networkx_labels(G, pos, ax=ax, font_size=6, font_weight='bold')

        ax.set_title(f'{layout_name} Layout', fontsize=12, fontweight='bold')
        ax.axis('off')

    # Додавання colorbar для дат створення директорій
    fig.suptitle('Directory Graph — Node Color by Folder Creation Date (Variant #4)',
                 fontsize=14, fontweight='bold')

    # Colorbar
    cbar_ax = fig.add_axes([0.92, 0.15, 0.02, 0.7])
    cbar = fig.colorbar(scalar_map, cax=cbar_ax)
    cbar.set_label('Folder creation date', fontsize=10)

    # Форматування міток colorbar як дати
    if dir_times:
        times = list(dir_times.values())
        tick_values = [min(times), (min(times) + max(times)) / 2, max(times)]
        tick_labels = [datetime.fromtimestamp(t).strftime('%Y-%m-%d\n%H:%M')
                       for t in tick_values]
        cbar.set_ticks(tick_values)
        cbar.set_ticklabels(tick_labels)

    plt.subplots_adjust(right=0.9, hspace=0.3, wspace=0.2)
    plt.show()


def main():
    # Кореневий каталог для аналізу — поточна директорія проєкту
    root_path = os.path.dirname(os.path.abspath(__file__))

    print(f"Аналіз директорії: {os.path.abspath(root_path)}")

    # Побудова графа
    G, dirs, files, dir_times = build_directory_graph(root_path)

    print(f"Вузлів (всього): {G.number_of_nodes()}")
    print(f"  Директорій: {len(dirs)}")
    print(f"  Файлів: {len(files)}")
    print(f"Ребер: {G.number_of_edges()}")

    # Візуалізація
    visualize_graph(G, dirs, files, dir_times)


if __name__ == '__main__':
    main()
