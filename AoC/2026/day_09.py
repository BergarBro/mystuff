
def calculate(grid) :
    size_y = len(grid)
    size_x = len(grid[0])
    cost = 0
    for i in range(size_y) :
        for j in range(size_x) :
            comp = grid[i][j]
            match comp:
                case "|":
                    mult = 2
                case "-":
                    mult = 3
                case "F":
                    mult = 5
                case "7":
                    mult = 7
                case "L":
                    mult = 11
                case "J":
                    mult = 13
                case _:
                    mult = 0
            cost += mult * (1 + i + j * 1000)
    return cost

def check_around(grid, x, y) :
    max_y = len(grid) - 1
    max_x = len(grid[0]) - 1
    block = [1,1,1,1]
    symbol = list("####")
    if y - 1 >= 0 :
        if grid[y - 1][x] in ["|", "7", "F"] :
            block[0] = 0
            symbol[0] = "+"
        elif grid[y - 1][x] == "." :
            block[0] = 0
            symbol[0] = "."

    if y + 1 <= max_y :
        if grid[y + 1][x] in ["|", "J", "L"] :
            block[1] = 0
            symbol[1] = "+"
        elif grid[y + 1][x] == "." :
            block[1] = 0
            symbol[1] = "."

    if x - 1 >= 0 :
        if grid[y][x - 1] in ["-", "L", "F"] :
            block[2] = 0
            symbol[2] = "+"
        elif grid[y][x - 1] == "." :
            block[2] = 0
            symbol[2] = "."

    if x + 1 <= max_x :
        if grid[y][x + 1] in ["-", "J", "7"] :
            block[3] = 0
            symbol[3] = "+"
        elif grid[y][x + 1] == "." :
            block[3] = 0
            symbol[3] = "."

    return (block, symbol)

with open("i_09","r") as file : 
    grid_string = file.readlines()
    grid = []
    for string in grid_string :
        string = string.strip("\n")
        grid.append(list(string))
    change = True
    while change :
        change = False
        for y in range(len(grid)) :
            for x in range(len(grid[0])) :
                comp = grid[y][x]
                if comp != "." :
                    continue

                block, symbol = check_around(grid, x, y)
                if sum(block) >= 3 :
                    continue

                if sum(block) == 2 :
                    match block:
                        case [0,0,1,1]:
                            symbol = "|"
                        case [1,1,0,0]:
                            symbol = "-"
                        case [1,0,1,0]:
                            symbol = "F"
                        case [1,0,0,1]:
                            symbol = "7"
                        case [0,1,1,0]:
                            symbol = "L"
                        case [0,1,0,1]:
                            symbol = "J"
                        case _:
                            symbol = "BAD"
                    grid[y][x] = symbol
                    change = True
                    continue

                if symbol.count("+") == 2 :
                    symbol = "".join(symbol).replace(".","#")
                    match symbol:
                        case "++##":
                            symbol = "|"
                        case "##++":
                            symbol = "-"
                        case "#+#+":
                            symbol = "F"
                        case "#++#":
                            symbol = "7"
                        case "+##+":
                            symbol = "L"
                        case "+#+#":
                            symbol = "J"
                        case _:
                            symbol = "BAD"
                    grid[y][x] = symbol
                    change = True
                    continue
                    
print(calculate(grid))


with open("i_09","r") as file : 
    grid_string = file.readlines()
    grid = []
    for string in grid_string :
        string = string.strip("\n")
        grid.append(list(string))
    change = True
    while change :
        change = False
        for y in range(len(grid)) :
            for x in range(len(grid[0])) :
                comp = grid[y][x]
                if comp != "." :
                    continue

                block, symbol = check_around(grid, x, y)
                if sum(block) >= 3 :
                    continue

                if sum(block) == 2 :
                    match block:
                        case [0,0,1,1]:
                            symbol = "|"
                        case [1,1,0,0]:
                            symbol = "-"
                        case [1,0,1,0]:
                            symbol = "F"
                        case [1,0,0,1]:
                            symbol = "7"
                        case [0,1,1,0]:
                            symbol = "L"
                        case [0,1,0,1]:
                            symbol = "J"
                        case _:
                            symbol = "BAD"
                    grid[y][x] = symbol
                    change = True
                    continue

                if symbol.count("+") == 2 :
                    symbol = "".join(symbol).replace(".","#")
                    match symbol:
                        case "++##":
                            symbol = "|"
                        case "##++":
                            symbol = "-"
                        case "#+#+":
                            symbol = "F"
                        case "#++#":
                            symbol = "7"
                        case "+##+":
                            symbol = "L"
                        case "+#+#":
                            symbol = "J"
                        case _:
                            symbol = "BAD"
                    grid[y][x] = symbol
                    change = True
                    continue

    change = True


                    
print(calculate(grid))