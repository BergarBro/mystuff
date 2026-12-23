import regex as re
from tqdm import tqdm
import time
import math

with open("i_11.txt","r") as file1 :
    assembly_string = file1.readlines()
    item = 2026
    string = f"acc = {item}\n"
    # file2.write()
    for line in assembly_string :
        if line.find("if") != -1 :
            string += line[:-1] + " else acc\n"
        else :
            string += line
    string += "\nprint(acc)\n"

exec(string)


def compute(id, values) :
    if values[0] == "acc" :
        n = int(values[1])
        return id - n
    n = int(values[0])
    return n - id

with open("i_11_p.txt","r") as file :
    begin = time.time()
    assembly_string = file.readlines()
    ids = set()
    ids.add(2026)
    size = len(assembly_string)

    for i in range(size) :
        line = assembly_string[size - i - 1].replace("\n","").replace(" ","")[4:]
        values = re.findall(r'[-+]{0,1}\d+|[-+]{0,1}acc|[<>]',line)
        if len(values) == 2 :
            new_ids = set()
            for id in ids :
                new_ids.add(compute(id, values))
            ids = new_ids
        else :
            new_ids = set()
            for id in ids :
                program = "con.append(id " + values[3] + values[4] + ")"
                con = []
                exec(program,{"con":con, "id":id})
                if not con.pop() :
                    new_ids.add(id)
                id = compute(id, values)
                exec(program,{"con":con, "id":id})
                if con.pop() :
                    new_ids.add(id)
            ids = new_ids
            # print(ids)
        # print(f"{i} of {size} : {len(ids)}")
    end = time.time()
print(f"{len(ids)} (time: {round((end - begin)*10**3,3)} ms)")

def compute2(ids, values, new_ids) :
    # temp = set()
    if values[0] == "acc" :
        n = int(values[1])
        for id in ids :
            new_ids.add(id - n)
    else :
        n = int(values[0])
        for id in ids :
            new_ids.add(n - id)
    # return temp

def find_index(list, value) : # finds index that is bigger or equal then value, find_index([1,2,3,4,5],2) => 1
    first = 0
    last = len(list)-1
    if list[last] < value :
        return last + 1
    if len(list) == 1 :
        if list[0] >= value :
            return 0
        return 1
    while True :
        mid = math.ceil((last - first) / 2 + first)
        # print(first, last, mid)
        if last - first == 1 :
            if list[first] >= value :
                return first
            return last
        if list[mid] <= value :
            first = mid
        else :
            last = mid

# l = sorted([2,4,6,8,10,12,14,16])
# h = l[7:]
# print(find_index(l,4))

with open("i_11.txt","r") as file :
    begin = time.time()
    assembly_string = file.readlines()
    ids = set()
    ids.add(2026)
    size = len(assembly_string)

    adder = 0
    for i in range(size) :
        line = assembly_string[size - i - 1].replace("\n","").replace(" ","")[4:]
        values = re.findall(r'[-+]{0,1}\d+|[-+]{0,1}acc|[<>]',line)
        new_ids = set()
        if len(values) == 2 :
            if values[0] == "acc" :
                n = int(values[1])
                new_ids = ids
                adder += - n
            else :
                n = int(values[0])
                adder += n
                for id in ids :
                    new_ids.add(- id)
        else :
            for id in ids :
                new_ids.add(id + adder)
            ids = new_ids
            new_ids = set()
            adder = 0
            ids_l = sorted(list(ids))
            # print(values)
            if values[0] == "acc" :
                x1 = int(values[4])
                x2 = int(values[1]) + x1
                index1 = find_index(ids_l, x1)
                index2 = find_index(ids_l, x2)
                if values[3] == ">" :
                    # Pass
                    new_ids = set.union(set(ids_l[:index1+1]))
                    # Convert
                    compute2(ids_l[index2:],values,new_ids)
                else :
                    # Pass
                    new_ids = set.union(set(ids_l[index1:]))
                    # Convert
                    compute2(ids_l[:index2+1],values,new_ids)
            else :
                x1 = int(values[4])
                x2 = int(values[0]) - x1
                index1 = find_index(ids_l, x1)
                index2 = find_index(ids_l, x2)
                if values[3] == ">" :
                    # Pass
                    new_ids = set.union(set(ids_l[:index1+1]))
                    # Convert
                    compute2(ids_l[:index2+1],values,new_ids)
                else :
                    # Pass
                    new_ids = set.union(set(ids_l[index1:]))
                    # Convert
                    compute2(ids_l[index2:],values,new_ids)
        ids = new_ids
        # print(ids)
        print(f"Line {size - i} of {size} : {len(ids)} (time: {round((time.time() - begin)*10**3,3)} ms) ")
    end = time.time()
print(f"{len(ids)} (time: {round((end - begin)*10**3,3)} ms)")