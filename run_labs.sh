#!/bin/bash
# Скрипт для запуску лабораторних робіт
# Використання: ./run_labs.sh [1|2|3|4|5|all]

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

run_lab() {
    local num="$1"
    local file="${SCRIPT_DIR}/lab0${num}_solution.py"

    if [[ ! -f "$file" ]]; then
        echo "Помилка: файл $file не знайдено!"
        return 1
    fi

    echo "=========================================="
    echo "  Запуск лабораторної роботи №${num}"
    echo "=========================================="
    python3 "$file"
    echo ""
}

show_usage() {
    echo "Використання: $0 [1|2|3|4|5|all]"
    echo ""
    echo "  1   - Лабораторна 01: Графіки Matplotlib"
    echo "  2   - Лабораторна 02: Векторні та тензорні поля"
    echo "  3   - Лабораторна 03: Анімація (GIF)"
    echo "  4   - Лабораторна 04: Бінарне дерево пошуку"
    echo "  5   - Лабораторна 05: Граф NetworkX"
    echo "  all - Запустити всі лабораторні послідовно"
}

if [[ $# -eq 0 ]]; then
    show_usage
    exit 0
fi

case "$1" in
    1|2|3|4|5)
        run_lab "$1"
        ;;
    all)
        for i in 1 2 3 4 5; do
            run_lab "$i"
        done
        ;;
    *)
        echo "Невідомий аргумент: $1"
        show_usage
        exit 1
        ;;
esac
