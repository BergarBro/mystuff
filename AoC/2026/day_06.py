import regex as re
import math
import numpy as np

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
    while len(nodes) > 1 :
        nodes_remove = []
        for k, v in nodes.items() :
            if v[0] == 2 or v[0] == 3 :
                nodes_remove.append(k)
        for node in nodes_remove :
            _, node_l = nodes[node]
            for con_node in node_l :
                nodes[con_node][1].remove(node)
                nodes[con_node][0] -= 1
            nodes.pop(node)

print(nodes)


grid = {}
positions = {}
placed_nodes = set()
side_len = 0

def place_node(node, x, y) :
    grid[(x,y)] = node
    positions[node] = (x,y)
    placed_nodes.add(node)

def print_grid() :
    for y in range(side_len) :
        row = []
        for x in range(side_len) :
            row.append(str(grid.get((x,y),"@")))
        row_s = "--".join(row)
        print(row_s)
        if y < side_len - 1 :
            n_row_s = "|" + "  |"*(side_len - 1)
            print(n_row_s)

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

    side_len = int(math.sqrt(len(nodes)))
    x = 0
    y = 0
    while y < side_len :
        for k, v in nodes.items() :
            new_con = [con for con in v[1] if con not in placed_nodes]
            if k in placed_nodes :
                v[0] = 0
            else :
                v[0] = len(new_con)
        if y == side_len - 1 :
            corner_neighbors = 1
            side_neighbors = 2
        else :
            corner_neighbors = 2
            side_neighbors = 3
        corners = [node for node, value in nodes.items() if value[0] == corner_neighbors]
        if y == 0 :
            frs_corner = corners.pop(0)
            place_node(frs_corner, x, y)
            x += 1
            sides = [(node, value) for node, value in nodes.items() if value[0] == side_neighbors]
            while True :
                if x == side_len - 1:
                    break
                next_node = sides.pop(0)
                if grid[(x-1,y)] in next_node[1][1] :
                    place_node(next_node[0], x, y)
                    x += 1
                else :
                    sides.append(next_node)
            for corner in corners :
                if corner in nodes[grid[(x-1,y)]][1] :
                    place_node(corner, x, y)
                    x = 0
                    y += 1
                    break
        else :
            for corner in corners :
                if corner in nodes[grid[(x,y-1)]][1] :
                    place_node(corner, x, y)
                    corners.remove(corner)
                    x += 1
            sides = [(node, value) for node, value in nodes.items() if value[0] == side_neighbors]
            while True :
                if x == side_len - 1:
                    break
                next_node = sides.pop(0)
                if grid[(x-1,y)] in next_node[1][1] and  grid[(x,y-1)] in next_node[1][1] :
                    place_node(next_node[0], x, y)
                    x += 1
                else :
                    sides.append(next_node)
            for corner in corners :
                if corner in nodes[grid[(x-1,y)]][1] :
                    place_node(corner, x, y)
                    x = 0
                    y += 1
                    break

    node_1 = 1
    node_2 = 2
    node_3 = 3
    node_  = 2026

    # x_1    = 11
    # x_2    = 10
    # x_3    = 12
    # y_1    = 20
    # y_2    = 22
    # y_3    = 20

    x_1    = 47
    x_2    = 29
    x_3    = 56
    y_1    = 30
    y_2    = 59
    y_3    = 35

    A = np.array([[positions[node_1][0], positions[node_2][0], positions[node_3][0]], [positions[node_1][1], positions[node_2][1], positions[node_3][1]], [1, 1, 1]])
    B = np.array([[x_1, x_2, x_3], [y_1, y_2, y_3], [1, 1, 1]])

    C = B @ np.linalg.inv(A)

    node_cord = C @ np.array([[positions[node_][0]],[positions[node_][1]],[1]])

    print(node_cord)
    