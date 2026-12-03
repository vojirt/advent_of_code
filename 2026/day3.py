import numpy as np
from einops import rearrange

if __name__ == "__main__":
    with open('data.txt') as f:
        lines = []
        for line in f.readlines():
            lines.append([1 if c == '#' else 0 for c in line.rstrip('\n')])

    forest_orig = np.array(lines, dtype=int)

    total = 0
    for sz in range(2, np.min(forest_orig.shape)+1):
        kernel = np.zeros(sz)
        kernel[0] = 1
        kernel[-1] = 1
        forest = forest_orig.copy()
        for i in range(0, forest.shape[0]):
            forest[i, :] = np.convolve(forest[i, :], kernel, mode="same")
        for i in range(0, forest.shape[1]):
            forest[:, i] = np.convolve(forest[:, i], kernel, mode="same")
        total += np.sum(forest == 4)
    print(total)

    total = 0
    for sz in range(2, np.min(forest_orig.shape)+1):
        meshgrid = np.stack(np.meshgrid(np.linspace(0, forest_orig.shape[1]-sz, forest_orig.shape[1]-sz + 1, dtype=int), np.linspace(0, forest_orig.shape[0]-sz, forest_orig.shape[0]-sz + 1, dtype=int)), axis=2).reshape((-1, 2))
        for i in range(0, sz-1):
            offsets = np.array([[0,i], [i, sz-1], [sz-1, sz-1-i], [sz-1-i, 0]], dtype=int)
            pts = rearrange(meshgrid[:, None, :] + offsets[None, :, :], "p o d -> (p o) d")
            values = rearrange(forest_orig[pts[:, 0], pts[:, 1]], "(p o) -> p o", o=offsets.shape[0])
            total += np.sum(np.sum(values, axis=-1) == 4)
    print(total)
