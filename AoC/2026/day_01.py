
# revers = True   # Part 1
revers = False  # Part 2

with open("i_01","r") as file :
    l = file.readlines()
    dic = {}
    for line in l :
        line_int = int(line)
        dic[line_int] = dic.get(line_int,0) + 1
    lis = [(k,v) for k,v in dic.items()]
    lis.sort(key= lambda x : x[1] ,reverse=revers)

    prod = 1
    for i in range(3) :
        prod *= lis[i][0]

print(prod)