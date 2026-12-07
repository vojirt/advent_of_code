import numpy as np
import networkx as nx
import math
from matplotlib import pyplot as plt

if __name__ == "__main__":
    with open("data.txt", 'r') as f:
        instructions = [l.rstrip('\n') for l in f.readlines()]

    wires = {}
    G = nx.Graph()
    for inst in instructions:
        fr,to = inst.split('-')
        fr = int(fr)
        to = list(map(int, to.split(',')))
        wires[fr] = wires.get(fr, []) + to
        for t in to:
            G.add_edge(str(fr), str(t), weight=1)
            wires[t] = wires.get(t, []) + [fr]

    board_size = int(math.sqrt(len(wires)))
    corners = []
    counts = {i:0 for i in range(5)}
    for k,v in wires.items():
        counts[len(v)] += 1
        if len(v) == 2:
            corners.append(k)

    assert counts[2] == 4
    assert counts[3] == (board_size-2)*4
    assert counts[4] == (board_size-2)**2

    part1 = True
    center = -1
    if part1:
        for k,v in wires.items():
            if len(v) != 4:
                continue
            lengths = set()
            for c in corners:
                min_length = nx.shortest_path_length(G, source=str(k), target=str(c))
                lengths.add(min_length)
            if len(set(lengths)) == 1:
                print(k, lengths)
                center = k
                break


    id1 = np.array([47,30])
    id2 = np.array([29,59])
    id3 = np.array([56,35])

    sz = int(math.sqrt(2*board_size**2))*2
    meshgrid = np.meshgrid(np.arange(sz+1), np.arange(sz+1))
    pts = np.stack(meshgrid, axis=2)

    def hough_voting(sources, dists):
        maps = []
        for s,d in zip(sources, dists):
            maps.append(np.sum(np.abs(pts - s), axis=-1) == d)
        return np.prod(np.stack(maps, axis=2), axis=2)

    sources = [id1, id2, id3]
    img = hough_voting(sources, [nx.shortest_path_length(G, source=str(i+1), target=str(corners[0])) for i in range(3)])
    possibilities = np.where(img)
    points_c0 = pts[possibilities[0][:], possibilities[1][:], :]
    solutions = []
    for c0 in points_c0:
        img = hough_voting(sources + [c0], [nx.shortest_path_length(G, source=str(i+1), target=str(corners[1])) for i in range(3)] + [nx.shortest_path_length(G, source=str(corners[0]), target=str(corners[1]))])
        possibilities = np.where(img)
        points_c1 = pts[possibilities[0][:], possibilities[1][:], :]
        if len(points_c1) == 0:
            continue
        for c1 in points_c1:
            img = hough_voting(sources + [c0, c1], [nx.shortest_path_length(G, source=str(i+1), target=str(corners[2])) for i in range(3)] + [nx.shortest_path_length(G, source=str(corners[0]), target=str(corners[2])), nx.shortest_path_length(G, source=str(corners[1]), target=str(corners[2]))])
            possibilities = np.where(img)
            points_c2 = pts[possibilities[0][:], possibilities[1][:], :]
            if len(points_c2) == 0:
                continue
            for c2 in points_c2:
                img = hough_voting(sources + [c0, c1, c2], [nx.shortest_path_length(G, source=str(i+1), target=str(corners[3])) for i in range(3)] +
                                   [nx.shortest_path_length(G, source=str(corners[0]), target=str(corners[3])), nx.shortest_path_length(G, source=str(corners[1]), target=str(corners[3])), nx.shortest_path_length(G, source=str(corners[2]), target=str(corners[3]))])
                possibilities = np.where(img)
                points_c3 = pts[possibilities[0][:], possibilities[1][:], :]
                if len(points_c3) == 0:
                    continue
                assert len(points_c3) == 1, "Ups ..."
                solutions.append([c0, c1, c2, points_c3[0]])

    assert len(solutions) == 1, "Ups 2 ..."

    vote = hough_voting(sources + solutions[0], [nx.shortest_path_length(G, source=str(i+1), target="2026") for i in range(3)] + [nx.shortest_path_length(G, source=str(corners[i]), target="2026") for i in range(4)])
    possibilities = np.where(vote)
    point2026 = pts[possibilities[0][:], possibilities[1][:], :]
    print(point2026[0])
