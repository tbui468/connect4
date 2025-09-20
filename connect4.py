def print_grid(grid):
    for row in range(len(grid)):
        print(''.join(grid[row]))

def player_turn(hint, token):
    col = int(input(hint))
    for row in range(5, -1, -1):
        if grid[row][col] == '-':
            grid[row][col] = token
            return row, col

    return -1, -1

def horizontal_win(grid, row, token):
    count = 0
    for val in grid[row]:
        if val == token:
            count += 1
            if count == 4:
                return True
        else:
            count = 0

    return False

#Left as an exercise for student
def vertical_win(grid, col, token):
    return False

def down_diagonal_win(grid, row, col, token):
    startrow = row
    startcol = col
    while startrow > 0 and startcol > 0:
        startrow -= 1
        startcol -= 1

    endrow = row
    endcol = col
    while endrow < 5 and endcol < 6:
        endrow += 1
        endcol += 1

    currow = startrow
    curcol = startcol
    count = 0
    while not (currow > endrow and curcol > endcol):
        if grid[currow][curcol] == token:
            count += 1
            if count == 4:
                return True
        else:
            count = 0
        currow += 1
        curcol += 1

    return False

#Left as an exercise for student
def up_diagonal_win(grid, row, col, token):
    return False

grid = []
for i in range(6):
    grid.append(['-'] * 7)

print_grid(grid)

while True:
    row, col = player_turn("Player 1:", "X")
    print_grid(grid)
    if horizontal_win(grid, row, "X") or vertical_win(grid, col, "X") or up_diagonal_win(grid, row, col, "X") or down_diagonal_win(grid, row, col, "X"):
        print("Player 1 wins!")
        break

    row, col = player_turn("Player 2:", "O")
    print_grid(grid)
    if horizontal_win(grid, row, "O") or vertical_win(grid, col, "O") or up_diagonal_win(grid, row, col, "O") or down_diagonal_win(grid, row, col, "O"):
        print("Player 2 wins!")
        break
