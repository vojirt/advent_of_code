import numpy as np

def dist_of_i_to_j(i, j, dist):
    i_idx = dist.index(i)
    j_idx = dist.index(j)
    if i_idx == j_idx:
        return len(dist)
    else:
        return (j_idx - i_idx) % len(dist)

if __name__ == "__main__":
    with open('data.txt') as f:
        inst = "r" + f.read().rstrip('\n')

    dist = list("roygbv")

    movement = {k: {} for k in dist}
    for k in dist:
        movement[k] = {kk: dist_of_i_to_j(k, kk, dist) for kk in dist}

    d = 0
    for i in range(1, len(inst)):
        d += movement[inst[i-1]][inst[i]]

    print(d)

    inst = inst[1:]
    d = 0
    remaining_nodes = dist
    while len(remaining_nodes) > 0:
        current_node = remaining_nodes[0]
        remaining_nodes = remaining_nodes[1:]
        count = inst.count(current_node)
        if count > 0:
            d += count*len(dist)
            inst = inst.replace(current_node, "")

        largest = sorted(movement[current_node].items(), key=lambda item: item[1])[::-1]
        for k,v in largest:
            if k != current_node and k in inst and k in remaining_nodes:
                index = inst.index(k)
                index_r = remaining_nodes.index(k)
                d += v
                inst = inst[:index] + inst[index+ 1:]
                remaining_nodes = remaining_nodes[index_r:index_r+1] + remaining_nodes[:index_r] + remaining_nodes[index_r+1:]
                break

    print(d)
