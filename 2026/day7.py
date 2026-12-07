import numpy as np
from functools import partial


def value_of(nodes, node):
    if nodes[node]["op"] == "a":
        return nodes[node]["args"]
    else:
        return operation(nodes, nodes[node]["op"], nodes[node]["args"])

def operation(nodes, op, args):
    if op == "between":
        return (value_of(nodes, args[0]) + value_of(nodes, args[1])) // 2
    if op == "add":
        if isinstance(args[0], np.ndarray):
            return value_of(nodes, args[1]) + args[0]
        else:
            return value_of(nodes, args[1]) + args[0](nodes)
    assert False, "Ups 1 ..."

def parse_inst(inst):
    splits = inst.split(' ')
    op = ""
    args = None
    if splits[2][0] == 'a':
        op = "a"
        args = np.array([int(s) for s in splits[3].split(',')])
    elif splits[2][0] == 'b':
        op = "between"
        args = [splits[3], splits[5]]
    else:
        op = "add"
        args = [np.array([int(s) for s in splits[2].split(',')]), splits[4]]
    return splits[0], {"op": op, "args": args}


if __name__ == "__main__":
    with open("data.txt", 'r') as f:
        instructions = [l.rstrip('\n') for l in f.readlines()]

    nodes = {}
    for i, inst in enumerate(instructions):
        k, v = parse_inst(inst)
        nodes[k] = v

    print(value_of(nodes, "SHOVEL"))
