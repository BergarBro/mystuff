import sys
import time

sys.setrecursionlimit(10000)

total_path1 = []


def find_home(maze,x,y,last_x,last_y) :
    if maze[y][x] == "S" :
        return 0
    else :
        up = 10**10
        down = 10**10
        left = 10**10
        right = 10**10
        if y - 1 != last_y and maze[y - 1][x] != "#" :
            up = find_home(maze, x, y - 1, x, y) + 1 

        if y + 1 != last_y and maze[y + 1][x] != "#" :
            down = find_home(maze, x, y + 1, x, y) + 1

        if x - 1 != last_x and maze[y][x - 1] != "#" :
            left = find_home(maze, x - 1, y, x, y) + 1

        if x + 1 != last_x and maze[y][x + 1] != "#" :
            right = find_home(maze, x + 1, y, x, y) + 1

        return min(up, down, left, right)
  

with open("i_10","r") as file : 
    begin = time.time()
    maze_string = file.readlines()
    mazes = []
    new_maze = True
    for line in maze_string :
        if new_maze :
            maze = []
            new_maze = False
        if line == "\n" :
            mazes.append(maze)
            new_maze = True
        else :
            maze.append(line)
    mazes.append(maze)

    # total_path1 = []
    for maze in mazes :
        path = 0
        for y, line in enumerate(maze) :
            x = line.find("@")
            while x != -1 :
                line = line.replace("@",".",1)

                path += find_home(maze,x,y,-1,-1)
                
                x = line.find("@")
        total_path1.append(path)
    acc = 1
    for value in total_path1 :
        acc *= value
    
print(total_path1)
print(acc)
print(f"(time: {round((time.time() - begin)*10**3,3)} ms) ")

def find_home_2(maze_setup) :
    maze    = maze_setup[0]
    xs      = maze_setup[1]
    ys      = maze_setup[2]
    last_xs = maze_setup[3]
    last_ys = maze_setup[4]
    current_value = maze_setup[5]
    best_values = maze_setup[6]
    so_far_best = maze_setup[7]
    max_value = maze_setup[8]
    n = len(xs)

    # print(current_value)

    if current_value > max_value or current_value > so_far_best[0]:
        return

    pos_value = best_values.get(tuple(xs+ys),10**10)
    if pos_value < current_value :
        return

    best_values[tuple(xs+ys)] = current_value

    found_shelter = True
    for i in range(n) :
        if maze[ys[i]][xs[i]] != "S" :
            found_shelter = False
            break
    if found_shelter :
        if current_value < so_far_best[0] :
            so_far_best[0] = current_value
        # print(current_value)
        return 


    new_xs = []
    new_ys = []
    new_last_xs = []
    new_last_ys = []
    move = False
    for i in range(n) :
        
        if ys[i] - 1 != last_ys[i] and maze[ys[i] - 1][xs[i]] != "#" :
            move = True
        new_xs.append(xs[i])
        new_last_xs.append(xs[i])
        new_ys.append(ys[i] - 1 if maze[ys[i] - 1][xs[i]] != "#" else ys[i])
        new_last_ys.append(ys[i])

    if move :
        find_home_2([maze, new_xs, new_ys, new_last_xs, new_last_ys, current_value + 1, best_values, so_far_best, max_value])
    
    new_xs = []
    new_ys = []
    new_last_xs = []
    new_last_ys = []
    move = False
    for i in range(n) :
        
        if ys[i] + 1 != last_ys[i] and maze[ys[i] + 1][xs[i]] != "#" :
            move = True
        new_xs.append(xs[i])
        new_last_xs.append(xs[i])
        new_ys.append(ys[i] + 1 if maze[ys[i] + 1][xs[i]] != "#" else ys[i])
        new_last_ys.append(ys[i])

    if move :
        find_home_2([maze, new_xs, new_ys, new_last_xs, new_last_ys, current_value + 1, best_values, so_far_best, max_value])
       
    new_xs = []
    new_ys = []
    new_last_xs = []
    new_last_ys = []
    move = False
    for i in range(n) :
        
        if xs[i] - 1 != last_xs[i] and maze[ys[i]][xs[i] - 1] != "#" :
            move = True
        new_xs.append(xs[i] - 1 if maze[ys[i]][xs[i] - 1] != "#" else xs[i])
        new_last_xs.append(xs[i])
        new_ys.append(ys[i])
        new_last_ys.append(ys[i])

    if move :
        find_home_2([maze, new_xs, new_ys, new_last_xs, new_last_ys, current_value + 1, best_values, so_far_best, max_value])
    
    new_xs = []
    new_ys = []
    new_last_xs = []
    new_last_ys = []
    move = False
    for i in range(n) :
        
        if xs[i] + 1 != last_xs[i] and maze[ys[i]][xs[i] + 1] != "#" :
            move = True
        new_xs.append(xs[i] + 1 if maze[ys[i]][xs[i] + 1] != "#" else xs[i])
        new_last_xs.append(xs[i])
        new_ys.append(ys[i])
        new_last_ys.append(ys[i])

    if move :
        find_home_2([maze, new_xs, new_ys, new_last_xs, new_last_ys, current_value + 1, best_values, so_far_best, max_value])


with open("i_10","r") as file : 
    maze_string = file.readlines()
    mazes = []
    new_maze = True
    for line in maze_string :
        if new_maze :
            maze = []
            new_maze = False
        if line == "\n" :
            mazes.append(maze)
            new_maze = True
        else :
            maze.append(line)
    mazes.append(maze)

    total_path2 = []
    for i, maze in enumerate(mazes) :
        # count = 0
        path = 0
        best_values = {}
        maze_setup = [maze,[],[],[],[],0,best_values,[10**10],total_path1[i]]
        shelter_loc = [[],[]]
        for y, line in enumerate(maze) :
            x1 = line.find("@")
            x2 = line.find("S")
            found_start = False
            while x1 != -1 :
                line = line.replace("@",".",1)

                maze_setup[1].append(x1)
                maze_setup[2].append(y)
                maze_setup[3].append(-1)
                maze_setup[4].append(-1)
                
                x1 = line.find("@")

            while x2 != -1 :
                line = line.replace("S",".",1)

                shelter_loc[0].append(x2)
                shelter_loc[1].append(y)

                x2 = line.find("S")

        # print(shelter_loc)
        # print(maze_setup)
        find_home_2(maze_setup)
        path = best_values.get(tuple(shelter_loc[0] + shelter_loc[1]),-1)
        print(path)
        print(f"(time: {round((time.time() - begin)*10**3,3)} ms) ")
        total_path2.append(path)
    acc = 1
    for value in total_path2 :
        acc *= value

print(total_path2)
print(acc)


# Best Path Part 2: [30, ]