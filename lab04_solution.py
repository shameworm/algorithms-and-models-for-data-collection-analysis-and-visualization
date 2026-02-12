"""
Лабораторна робота 04 - Бінарне дерево пошуку (Варіант №4)
Студент №4: Цілі числа в діапазоні [-500, 0].
Візуалізація за алгоритмом Д. Кнута.
"""

import random
import matplotlib.pyplot as plt


class Node:
    """Вузол бінарного дерева пошуку."""

    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class Tree:
    """Бінарне дерево пошуку (BST)."""

    def __init__(self):
        self.root = None

    def insert(self, key):
        """Вставка нового ключа у дерево."""
        if self.root is None:
            self.root = Node(key)
        else:
            self._insert_recursive(self.root, key)

    def _insert_recursive(self, node, key):
        """Рекурсивна вставка ключа."""
        if key < node.key:
            if node.left is None:
                node.left = Node(key)
            else:
                self._insert_recursive(node.left, key)
        elif key > node.key:
            if node.right is None:
                node.right = Node(key)
            else:
                self._insert_recursive(node.right, key)
        # Якщо ключ вже існує — ігноруємо

    def inorder(self):
        """Симетричний (in-order) обхід дерева."""
        result = []
        self._inorder_recursive(self.root, result)
        return result

    def _inorder_recursive(self, node, result):
        """Рекурсивний симетричний обхід."""
        if node is not None:
            self._inorder_recursive(node.left, result)
            result.append(node.key)
            self._inorder_recursive(node.right, result)


def knuth_layout(tree):
    """
    Алгоритм Д. Кнута для розміщення вузлів бінарного дерева:
    - X-координата = порядковий номер при симетричному (in-order) обході
    - Y-координата = від'ємна глибина (корінь зверху)

    Повертає словник {ключ: (x, y)} та список ребер [(ключ1, ключ2)].
    """
    positions = {}
    edges = []
    counter = [0]  # Лічильник для in-order позиції

    def _assign_positions(node, depth):
        """Рекурсивне призначення координат вузлам."""
        if node is None:
            return

        # Спочатку лівий піддерево
        _assign_positions(node.left, depth + 1)

        # Поточний вузол
        positions[node.key] = (counter[0], -depth)
        counter[0] += 1

        # Додаємо ребра до дочірніх вузлів
        if node.left is not None:
            edges.append((node.key, node.left.key))
        if node.right is not None:
            edges.append((node.key, node.right.key))

        # Потім праве піддерево
        _assign_positions(node.right, depth + 1)

    _assign_positions(tree.root, 0)
    return positions, edges


def visualize_tree(tree, values):
    """Візуалізація бінарного дерева пошуку за допомогою matplotlib."""
    positions, edges = knuth_layout(tree)

    fig, ax = plt.subplots(figsize=(14, 8))

    # Малювання ребер
    for parent_key, child_key in edges:
        px, py = positions[parent_key]
        cx, cy = positions[child_key]
        ax.plot([px, cx], [py, cy], 'b-', linewidth=1.5, alpha=0.6)

    # Малювання вузлів
    for key, (x, y) in positions.items():
        ax.plot(x, y, 'o', markersize=20, color='steelblue',
                markeredgecolor='navy', markeredgewidth=1.5, zorder=5)
        ax.text(x, y, str(key), ha='center', va='center',
                fontsize=7, fontweight='bold', color='white', zorder=6)

    ax.set_title('Binary Search Tree — Knuth Layout (Variant #4)\n'
                 'Values: integers in [-500, 0]', fontsize=13)
    ax.set_xlabel('In-order position')
    ax.set_ylabel('Depth (negative)')
    ax.grid(True, alpha=0.3)
    ax.set_axisbelow(True)

    plt.tight_layout()
    plt.show()


def main():
    # Генерація випадкових цілих чисел у діапазоні [-500, 0]
    random.seed(4)  # Фіксоване зерно для відтворюваності (варіант №4)
    values = random.sample(range(-500, 1), 18)

    print(f"Згенеровані значення ({len(values)} шт.): {sorted(values)}")

    # Побудова бінарного дерева пошуку
    tree = Tree()
    for v in values:
        tree.insert(v)

    # Симетричний обхід (перевірка — має бути відсортований)
    inorder_result = tree.inorder()
    print(f"Симетричний обхід (in-order): {inorder_result}")

    # Візуалізація
    visualize_tree(tree, values)


if __name__ == '__main__':
    main()
