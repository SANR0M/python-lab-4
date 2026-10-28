import random


def inputs_size():
    rows = int(input("Количество строк: "))
    cols = int(input("Количество столбцов: "))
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
            print("Функции пока не добавлены")

        elif choice == "5":
            break


if __name__ == "__main__":
    main()
