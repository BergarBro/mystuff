import sys

# sys.setrecursionlimit(10000)


def find_home(maze,x,y,last_x,last_y) :
    if maze[y][x] == "S" :
        return 0
    else :
        up = 10**10
        down = 10**10
        left = 10**10
        rigth = 10**10
        if y - 1 != last_y and maze[y - 1][x] != "#" :
            up = find_home(maze, x, y - 1, x, y) + 1 

        if y + 1 != last_y and maze[y + 1][x] != "#" :
            down = find_home(maze, x, y + 1, x, y) + 1

        if x - 1 != last_x and maze[y][x - 1] != "#" :
            left = find_home(maze, x - 1, y, x, y) + 1

        if x + 1 != last_x and maze[y][x + 1] != "#" :
            rigth = find_home(maze, x + 1, y, x, y) + 1

        return min(up, down, left, rigth)
  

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

    # mazes2 = []
    # for maze in mazes :

    total_path = 1
    for maze in mazes :
        path = 0
        for y, line in enumerate(maze) :
            x = line.find("@")
            while x != -1 :
                line = line.replace("@",".",1)

                path += find_home(maze,x,y,-1,-1)
                
                x = line.find("@")
        total_path *= path

    print(total_path)

    # print(mazes)
    # print(len(mazes))