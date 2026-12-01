
def fun1(n) :
    return n[1]

with open("i_01_1","r") as file :
    l = file.readlines()
    # print(l)
    # print(len(l))
    dic = {}
    for line in l :
        line_int = int(line)
        dic[line_int] = dic.get(line_int,0) + 1
    lis = [(k,v) for k,v in dic.items()]
    lis.sort(key= fun1,reverse=False)

    # print(lis)
    prod = 1
    for i in range(3) :
        prod *= lis[i][0]

print(prod)