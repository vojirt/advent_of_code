import numpy as np

if __name__ == "__main__":
    ids = {}
    with open('data.txt') as f:
        for line in f:
            k = int(line.rstrip('\n'))
            id = ids.get(k, 0)
            ids[k] = id + 1

    keys, values = zip(*ids.items())
    s = np.argsort(values, descending=True).astype(np.long)
    print (np.prod(np.array(keys)[s[:3]]))
    print (np.prod(np.array(keys)[s[-3:]]))
