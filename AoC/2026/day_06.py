import regex as re

with open("i_06","r") as file : 
    l = file.readlines()
    nodes = {}
    for n in l :
        numbers = re.findall(r'\d+',n)
        node_l = set()
        node = int(numbers[0])
        for d in numbers[1:] :
            d = int(d)
            node_l.add(d)
            _, con_node_l = nodes.get(d, [0, set()])
            con_node_l.add(node)
            nodes[d] = [0, con_node_l]
        _, old_node_l = nodes.get(node, [0, set()])
        node_l = node_l.union(old_node_l)
        nodes[node] = [0, node_l]
    for k, v in nodes.items() :
        v[0] = len(v[1])
    # print(nodes)
    while len(nodes) > 1 :
        # print(len(nodes))
        nodes_remove = []
        for k, v in nodes.items() :
            if v[0] == 2 or v[0] == 3 :
                nodes_remove.append(k)
        # print(nodes_remove)
        for node in nodes_remove :
            _, node_l = nodes[node]
            for con_node in node_l :
                nodes[con_node][1].remove(node)
                nodes[con_node][0] -= 1
            nodes.pop(node)
        # break

print(nodes)


with open("i_06","r") as file : 
    l = file.readlines()
    nodes = {}
    for n in l :
        numbers = re.findall(r'\d+',n)
        node_l = set()
        node = int(numbers[0])
        for d in numbers[1:] :
            d = int(d)
            node_l.add(d)
            _, con_node_l = nodes.get(d, [0, set()])
            con_node_l.add(node)
            nodes[d] = [0, con_node_l]
        _, old_node_l = nodes.get(node, [0, set()])
        node_l = node_l.union(old_node_l)
        nodes[node] = [0, node_l]
    for k, v in nodes.items() :
        v[0] = len(v[1])

    grid = {}
    direction = {}
    side_len = len(nodes)
    for i in range(side_len) :
        grid[i] = {}
    i = 0
    while len(nodes) > 1 :
        i += 1
        corners = []
        sides = []
        removed = []
        for k, v in nodes.items() :
            if v[0] == 2 :
                corners.append(k)
            elif v[0] == 3 :
                sides.append(k)    
        first_corner = corners.pop()
        direction[first_corner] = (0,0)
        check = False
        # while check :




        
        for node in nodes_remove :
            _, node_l = nodes[node]
            for con_node in node_l :
                nodes[con_node][1].remove(node)
                nodes[con_node][0] -= 1
            nodes.pop(node)
        
print(nodes)