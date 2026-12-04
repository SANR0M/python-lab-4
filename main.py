import random


def inputs_size():
    while True:
        try:
            rows = int(input("Количество строк: "))
            cols = int(input("Количество столбцов: "))
        except ValueError:
            print("Введите целые числа.")
            continue

        if rows <= 0 or cols <= 0:
            print("Количество строк и столбцов должно быть больше нуля.")
            continue

        return rows, cols


def create_manual(rows, cols):
    matrix = []
    for i in range(rows):
        row = []
        for j in range(cols):
            val = int(input(f"Элемент [{i}][{j}]: "))
            row.append(val)
        matrix.append(row)
    return matrix


def create_auto(rows, cols):
    matrix = []
    for _ in range(rows):
        row = []
        for _ in range(cols):
            row.append(random.randint(0, 100))
        matrix.append(row)
    return matrix


def view_matrix(matrix):
    for row in matrix:
        print(row)


def func2(matrix):
    print("Функция 2: Элементы заменены их квадратами")
    new_matrix = [[element**2 for element in row] for row in matrix]
    view_matrix(new_matrix)

def column_sums(matrix):
    return [sum(column) for column in zip(*matrix)]

def func6(matrix):
    print("Функция 6: Суммы строк и столбцов")
    print("Суммы строк:")
    for i, row in enumerate(matrix):
        print(f"Строка {i}: {sum(row)}")

    print("Суммы столбцов:")
    for j, col_sum in enumerate(column_sums(matrix)):
        print(f"Столбец {j}: {col_sum}")


def func11(matrix):
    print("Функция 11: Отрицательные элементы ниже главной диагонали")
    count = 0
    for i in range(1, len(matrix)):
        for j in range(min(i, len(matrix[i]))):
            if matrix[i][j] < 0:
                count += 1
    print(f"Количество отрицательных элементов: {count}")


def func21(matrix):
    print("Функция 21: Столбец с наибольшей суммой элементов")
    col_sums = column_sums(matrix)
    max_sum = max(col_sums)
    max_col_index = col_sums.index(max_sum)
    print(f"Суммы столбцов: {col_sums}")
    print(f"Столбец с наибольшей суммой: {max_col_index} (Сумма = {max_sum})")


def func27(matrix):
    print("Функция 27: Удаление столбца с максимальным элементом")
    max_val = matrix[0][0]
    max_col = 0
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            if matrix[i][j] > max_val:
                max_val = matrix[i][j]
                max_col = j

    print(f"Максимальный элемент: {max_val}, находится в столбце {max_col}")

    new_matrix = []
    for row in matrix:
        new_row = row[:max_col] + row[max_col + 1 :]
        new_matrix.append(new_row)

    print("Массив после удаления столбца:")
    view_matrix(new_matrix)


def main():
    matrix = []
    rows = cols = 0
    while True:
        print("\nГлавное меню:")
        print("1. Ввод размера массива")
        print("2. Создание массива")
        print("3. Просмотр массива")
        print("4. Выполнение функций")
        print("5. Выход")
        choice = input()

        if choice == "1":
            rows, cols = inputs_size()
            print(f"Размер установлен: {rows} строк, {cols} столбцов. ")
        elif choice == "2":
            print("\nСоздание массива:")
            print("1. Вручную")
            print("2. Автоматически")
            print("3. Назад")
            sub = input("Ваш выбор: ")
            if sub == "1":
                matrix = create_manual(rows, cols)
                print("Массив создан")
            elif sub == "2":
                matrix = create_auto(rows, cols)
                print("Массив создан.")
            elif sub == "3":
                continue
        elif choice == "3":
            print("\nВаш массив:")
            view_matrix(matrix)
        elif choice == "4":
            if not matrix:
                print("Сначала создайте массив (пункт 2)!")
                continue
            while True:
                print("\n--- Меню функций ---")
                print("1. Функция 2: Возвести элементы в квадрат")
                print("2. Функция 6: Суммы строк и столбцов")
                print("3. Функция 11: Отрицательные ниже главной диагонали")
                print("4. Функция 21: Столбец с наибольшей суммой")
                print("5. Функция 27: Удалить столбец с макс. элементом")
                print("0. Назад")
                f = input("Выберите функцию: ")
                if f == "1":
                    func2(matrix)
                elif f == "2":
                    func6(matrix)
                elif f == "3":
                    func11(matrix)
                elif f == "4":
                    func21(matrix)
                elif f == "5":
                    func27(matrix)
                elif f == "0":
                    break
                else:
                    print("Неверный выбор.")
        elif choice == "5":
            break


if __name__ == "__main__":
    main()
