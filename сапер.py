import random

def create_board(size, mines_count):
    board = [[' ' for _ in range(size)] for _ in range(size)]
    mines = set()


    while len(mines) < mines_count:
        x = random.randint(0, size - 1)
        y = random.randint(0, size - 1)
        mines.add((x, y))
    for (x, y) in mines:
        board[x][y] = 'M'
    return board, mines

def get_neighbors(size, x, y):
    neighbors = []
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx == 0 and dy == 0:
                continue
            nx, ny = x + dx, y + dy
            if 0 <= nx < size and 0 <= ny < size:
                neighbors.append((nx, ny))
    return neighbors

def count_mines(board, size):
    counts = [[0 for _ in range(size)] for _ in range(size)]
    for x in range(size):
        for y in range(size):
            if board[x][y] == 'M':
                continue
            count = 0
            for nx, ny in get_neighbors(size, x, y):
                if board[nx][ny] == 'M':
                    count += 1
            counts[x][y] = count
    return counts

def print_board(display_board):
    size = len(display_board)

    print("   " + " ".join([str(i) for i in range(size)]))
    for i, row in enumerate(display_board):
        print(f"{i:2} " + " ".join(row))

def main():
    size = 8
    mines_count = 10

    real_board, mines = create_board(size, mines_count)
    counts = count_mines(real_board, size)
    display_board = [[' ' for _ in range(size)] for _ in range(size)]  # Что видит игрок

    revealed = set()

    while True:
        print_board(display_board)
        try:
            inp = input("Введите координаты (x y): ")
            x_str, y_str = inp.strip().split()
            x, y = int(x_str), int(y_str)
            if not (0 <= x < size and 0 <= y < size):
                print("Некорректные координаты.")
                continue
        except:
            print("Пожалуйста, введите два числа через пробел.")
            continue

        if (x, y) in revealed:
            print("Эта ячейка уже открыта.")
            continue

        if real_board[x][y] == 'M':
            print("Вы попали на мину! Игра окончена.")

            for (mx, my) in mines:
                display_board[mx][my] = 'M'
            print_board(display_board)
            break
        else:

            def reveal(x, y):
                if (x, y) in revealed:
                    return
                revealed.add((x, y))
                val = str(counts[x][y]) if counts[x][y] > 0 else ' '
                display_board[x][y] = val
                if counts[x][y] == 0:
                    for nx, ny in get_neighbors(size, x, y):
                        if (nx, ny) not in revealed:
                            reveal(nx, ny)

            reveal(x, y)


            if len(revealed) == size*size - mines_count:
                print("Поздравляю! Вы выиграли!")

                for i in range(size):
                    for j in range(size):
                        if (i, j) in mines:
                            display_board[i][j] = 'M'
                print_board(display_board)
                break

if __name__ == "__main__":
    main()