"""Решение задачи о рюкзаке двумя способами.

Считает лучший вариант инвентаря через динамическое программирование
и полный перебор.
Выводит все комбинации с положительным счетом, удовлетворяющие условию.
Проверяет, возможно ли собрать положительный счет с инвентарем в 7 ячеек.
"""

START_SCORE = 15
ROWS = 2
COLS = 4
CAPACITY = ROWS * COLS
INVENTORY = [("винтовка", "r", 3, 25), ("пистолет", "p", 2, 15),
             ("боекомплект", "a", 2, 15), ("аптечка", "m", 2, 20),
             ("ингалятор", "i", 1, 5), ("нож", "k", 1, 15),
             ("топор", "x", 3, 20), ("оберег", "t", 1, 25),
             ("фляжка", "f", 1, 15), ("антидот", "d", 1, 10),
             ("еда", "s", 2, 20), ("арбалет", "c", 2, 20)]


def total_score(chosen):
    score = START_SCORE
    for item in INVENTORY:
        if item[1] in chosen:
            score += item[3]
        else:
            score -= item[3]
    return score


def best_by_value(capacity=CAPACITY):
    table = [[0 for _ in range(capacity + 1)]
             for _ in range(len(INVENTORY) + 1)]
    for i in range(1, len(INVENTORY) + 1):
        name, sign, weight, value = INVENTORY[i - 1]
        for w in range(capacity + 1):
            if_dont_bring = table[i - 1][w]
            if weight > w:
                if_bring = 0
            else:
                if_bring = value + table[i - 1][w - weight]
            table[i][w] = max(if_dont_bring, if_bring)
    w = capacity
    chosen = []
    for i in range(len(INVENTORY), 0, -1):
        name, sign, weight, value = INVENTORY[i - 1]
        if table[i][w] != table[i - 1][w]:
            chosen.append(sign)
            w -= weight
    return chosen


def search_for_fitting(capacity=CAPACITY):
    total = 2 ** len(INVENTORY)
    fitting = []
    for mask in range(total):
        chosen = []
        weight = 0
        for i in range(len(INVENTORY)):
            if (mask >> i) & 1:
                chosen.append(INVENTORY[i][1])
                weight += INVENTORY[i][2]
        if weight > capacity:
            continue
        fitting.append((chosen, total_score(chosen)))
    return fitting


def best_by_brute_force(capacity=CAPACITY):
    fitting = search_for_fitting(capacity)
    best_names, best_score = max(fitting, key=lambda option: option[1])
    return best_names


def print_grid(chosen):
    cells = []
    for item in INVENTORY:
        if item[1] in chosen:
            for _ in range(item[2]):
                cells.append(item[1])
    for row in range(ROWS):
        line = cells[row * COLS:row * COLS + COLS]
        print(",".join(f"[{sign}]" for sign in line))


def main():
    chosen = best_by_value()
    print_grid(chosen)
    print("Итоговые очки выживания:", total_score(chosen))
    print()

    fitting = search_for_fitting()
    count = 0
    print("Все комбинации, удовлетворяющие условию,"
          " с положительным общим счетом:")
    print()
    for items, score in fitting:
        if score > 0:
            count += 1
            print_grid(items)
            print("Счет:", score)
            print()
    print("Таких комбинаций всего:", count)
    print()

    print("Для случая с инвентарем в 7 ячеек:")
    experimental_kit = best_by_value(7)
    print("Лучший итог:")
    print_grid(experimental_kit)
    experimental_score = total_score(experimental_kit)
    print("Счет:", experimental_score)
    if experimental_score > 0:
        print("Решение есть и представлено выше.")
    else:
        print("Решение задачи с текущими условиями невозможно.")


if __name__ == "__main__":
    main()
