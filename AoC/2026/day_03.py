

with open("i_03.txt","r") as file :
    grid = file.readlines()
    n = len(grid)
    count = 0
    for i in range(n) :
        grid[i] = grid[i][0:n]
        for j in range(n) :
            c = grid[i][j]
            if c == "#" :
                for k in range(1,n-max(i,j)) :
                    if grid[i][j+k] == "#" and grid[i+k][j] == "#" and grid[i+k][j+k] == "#" :
                        count += 1

        
print(count)


with open("i_03.txt","r") as file :
    grid = file.readlines()
    n = len(grid)
    count = 0
    for i in range(n) :
        grid[i] = grid[i][0:n]
        for j in range(n) :
            c = grid[i][j]
            if c == "#" :
                for k in range(1,n-max(i,j)) :
                    for l in range(j+1) :
                        if i+k+l >= n :
                            continue
                        if grid[i+l][j+k] == "#" and grid[i+k][j-l] == "#" and grid[i+k+l][j+k-l] == "#" :
                            count += 1

        
print(count)