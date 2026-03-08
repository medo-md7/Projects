grid = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

def print_grid():
    for row in grid:
        print(row)

def check_winner(player):
    # Check rows
    for row in grid:
        if row[0] == row[1] == row[2] == player:
            return True
    # Check columns
    for col in range(3):
        if grid[0][col] == grid[1][col] == grid[2][col] == player:
            return True
    # Check diagonals
    if grid[0][0] == grid[1][1] == grid[2][2] == player:
        return True
    if grid[0][2] == grid[1][1] == grid[2][0] == player:
        return True
    return False

def X_O():
    while True:
        print_grid()
        x1 = int(input("Pick a number to put your X: "))
        # Place X
        for i in range(3):
            for j in range(3):
                if grid[i][j] == x1:
                    grid[i][j] = "X"

        if check_winner("X"):
            print_grid()
            print("The winner is X!")
            break

        print_grid()
        o1 = int(input("Pick a number to put your O: "))
        # Place O
        for i in range(3):
            for j in range(3):
                if grid[i][j] == o1:
                    grid[i][j] = "O"

        if check_winner("O"):
            print_grid()
            print("The winner is O!")
            break

X_O()