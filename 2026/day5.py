import numpy as np

def mul(a, b):
    return a*b

def div(a, b):
    return a//b

def octa(a, b):
    return int(str(oct(a))[2:])

def backspace(a, b):
    return 0 if a < 10 else int(str(a)[:-1])

def replace(a, b):
    return int(str(a).replace(b[0], b[1]))

def append(a, b):
    return int(b) if a == 0 else int(str(a) + b)


if __name__ == "__main__":
    with open('data.txt') as f:
        instructions = f.readline().replace("[", "").replace("]", "").rstrip("\n").split(" ")

    parsed_instructions = []
    for ins in instructions:
        if ins[0] == "*":
            parsed_instructions.append(("*", mul, int(ins[1:])))
        elif ins[0] == "/":
            parsed_instructions.append(("/", div, int(ins[1:])))
        elif ins[0] == "o":
            parsed_instructions.append(("o", octa, ""))
        elif ins[0] == "b":
            parsed_instructions.append(("b", backspace, ""))
        elif "->" in ins:
            parsed_instructions.append(("r", replace, ins.split("->")))
        else:
            parsed_instructions.append(("a", append, ins))

    values = [0]
    nodes = [(1, i[1](0, i[2])) for i in parsed_instructions]
    while len(nodes) > 0:
        last_node = nodes.pop()
        if last_node[0] == 3:
            values.append(last_node[1])
        else:
            nodes = nodes + [(last_node[0] + 1, i[1](last_node[1], i[2])) for i in parsed_instructions]

    print(np.sum(np.unique(values)))


    nodes = [(1, i[1](0, i[2])) for i in parsed_instructions]
    visited = []
    while len(nodes) > 0:
        last_node = nodes.pop()
        if last_node[1] not in visited:
            visited.append(last_node[1])
            new_nodes = [(last_node[0] + 1, i[1](last_node[1], i[2])) for i in parsed_instructions]
            for n in new_nodes:
                if len(str(n[1])) <= 4:
                    nodes.append(n)

    print(np.sum(np.unique(visited)))
