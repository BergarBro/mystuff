
def fun1(c, t) :
    if c == t :
        return 6
    pattern = "roygbvroygbv"
    pattern = pattern[pattern.find(c):]
    return pattern.find(t)

test1 = "obbvb"     # = 16
test2 = "roygbv"    # = 11
test3 = "vbgyor"    # = 30
test4 = "vvvvvv"    # = 35

with open("i_02","r") as file :
    ins = file.readline()
    c = "r"
    s = 0
    for i in ins :
        s += fun1(c,i)
        c = i

print(s)

test5 = "rybryb"                # = 32
test6 = "vrvbvg"                # = 33
test7 = "groovyyoyo"            # = 55
test8 = "roygbvroygbvroygbv"    # = 103

with open("i_02","r") as file :
    ins = file.readline()
    # ins = test8
    dic = {}
    for i in ins :
        dic[i] = dic.get(i,0) + 1
    c = "b"
    s = 0
    while len(dic.keys()) != 0 :
        if c in dic.keys() :
            s += fun1(c,c) * dic.pop(c)
            continue
        max_dist = 0
        max_k = ""
        for k in dic.keys() :
            new_dist = fun1(c,k)
            if max_dist < new_dist :
                max_dist = new_dist
                max_k = k
        s += max_dist
        dic[max_k] -= 1
        c = max_k
        
print(s)