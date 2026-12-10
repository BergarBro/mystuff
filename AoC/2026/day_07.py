import regex as re

global instructions
global locations
global located
global all_names

def find_location(name) :
    if located[name] :
        return locations[name]

    if instructions[name][0] == "from" :
        location = find_location(instructions[name][1])
        located[name] = True
        x = location[0] + locations[name][0]
        y = location[1] + locations[name][1]
        locations[name] = (x,y)
        return (x,y)

    if instructions[name][0] == "between" :
        node_1 = find_location(instructions[name][1])
        node_2 = find_location(instructions[name][2])
        located[name] = True
        x = (node_1[0] + node_2[0]) / 2
        y = (node_1[1] + node_2[1]) / 2
        return (x,y)

with open("i_07","r") as file : 
    instructions_strings = file.readlines()
    instructions = {}
    locations = {}
    located = {}
    for line in instructions_strings :
        name = re.findall(r'\w+(?= is)',line)[0]
        # print(name)
        if len(re.findall(r' is at ',line)) > 0 :
            cordinates = re.findall(r'\d+',line)
            located[name] = True
            locations[name] = (int(cordinates[0]),int(cordinates[1]))
            instructions[name] = ("non")
        elif len(re.findall(r' from ',line)) > 0 :
            offset = re.findall(r'[+-]\d+',line)
            # print(line)
            reference = re.findall(r'(?<= from )\w+',line)[0]
            # print(reference)
            located[name] = False
            locations[name] = (int(offset[0]),int(offset[1]))
            instructions[name] = ("from", reference, "non")
        elif len(re.findall(r' between ',line)) > 0 :
            node_1 = re.findall(r'(?<= between )\w+',line)[0]
            node_2 = re.findall(r'(?<= and )\w+',line)[0]
            located[name] = False
            locations[name] = (-1,-1)
            instructions[name] = ("between", node_1, node_2)
        else :
            print("Bad!")

print(find_location("SHOVEL"))


with open("i_07","r") as file : 
    instructions_strings = file.readlines()
    instructions = {}
    locations = {}
    located = {}
    all_names = set()
    for line in instructions_strings :
        name = re.findall(r'\w+(?= is)',line)[0]
        all_names.add(name)
        if len(re.findall(r' is at ',line)) > 0 :
            cordinates = re.findall(r'\d+',line)
            located[name] = True
            locations[name] = (int(cordinates[0]),int(cordinates[1]))
            instructions[name] = instructions.get(name,[]) + [("non")]

        elif len(re.findall(r' from ',line)) > 0 :
            offset = re.findall(r'[+-]\d+',line)
            reference = re.findall(r'(?<= from )\w+',line)[0]
            instructions[name] = instructions.get(name,[]) + [("from", reference, (int(offset[0]), int(offset[1])))]
            instructions[reference] = instructions.get(reference,[]) + [("from", name, (-int(offset[0]), -int(offset[1])))]
            all_names.add(reference)
            
        elif len(re.findall(r' between ',line)) > 0 :
            node_1 = re.findall(r'(?<= between )\w+',line)[0]
            node_2 = re.findall(r'(?<= and )\w+',line)[0]
            instructions[name] = instructions.get(name,[]) + [("between", node_1, node_2)]
            instructions[node_1] = instructions.get(node_1,[]) + [("double", node_2, name)]
            instructions[node_2] = instructions.get(node_2,[]) + [("double", node_1, name)]
            all_names.add(node_1)
            all_names.add(node_2)
            
        else :
            print("Bad!")

    all_known = set()
    for name in all_names :
        located[name] = located.get(name, False)
        if located[name] :
            all_known.add(name)
    size = len(all_names)
    size_ = len(all_known)
    old_count = 0
    count = 0
    while not located["X"] :
        old_count = count
        count = 0
        for i, name in enumerate(all_names) :
            if located[name] :
                count += 1
                continue

            for ins in instructions[name] :
                if ins[0] == "from" :
                    temp_node = ins[1]
                    if not located[temp_node] :
                        continue

                    x_offset, y_offset = ins[2]
                    x, y = locations[temp_node]
                    locations[name] = (x + x_offset, y + y_offset)
                    located[name] = True
                elif ins[0] == "between" :
                    temp_node_1 = ins[1]
                    temp_node_2 = ins[2]
                    if located[temp_node_1] and located[temp_node_2] :
                        x_1, y_1 = locations[temp_node_1]
                        x_2, y_2 = locations[temp_node_2]
                        x = (x_1 + x_2) / 2
                        y = (y_1 + y_2) / 2
                        locations[name] = (x, y)
                        located[name] = True
                elif ins[0] == "double" :
                    temp_node_1 = ins[1]
                    temp_node_2 = ins[2]
                    if located[temp_node_1] and located[temp_node_2] :
                        x_1, y_1 = locations[temp_node_1]
                        x_2, y_2 = locations[temp_node_2]
                        x = x_2 + (x_2 - x_1)
                        y = y_2 + (y_2 - y_1)
                        locations[name] = (x, y)
                        located[name] = True
                else :
                    print(i, name," Bad!")
        print(f"Known: {count / size * 100:3.2f} %")
        if old_count == count :
            while not located["X"] :
                for i, name in enumerate(all_names) :
                    if located[name] :
                        count += 1
                        continue
                    


print(locations["X"])
        