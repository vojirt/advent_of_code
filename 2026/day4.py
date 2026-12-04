import numpy as np

if __name__ == "__main__":
    with open('data.txt') as f:
        lines = []
        # part 1
        # for line in f.readlines():
        # # for line in ll:
        #     lines.append(list(line.rstrip('\n')))

        # part 2
        lines = ""
        for line in f.readlines():
            lines += line.rstrip('\n')
        lines = [list(lines)]

    total = 0
    for l in lines:
        arr = np.array(l)
        symbols = np.unique(arr)
        symbols = np.delete(symbols, np.nonzero(symbols=='?')[0])

        if len(symbols) <= 1:
            total += 1
            continue

        idxs = []
        for s in symbols:
            idxs.append(np.nonzero(arr == s)[0])

        val = len(arr)
        for m in range(len(symbols), len(arr)):
            mod_ids = [np.unique(np.remainder(id, m)).astype(int) for id in idxs]
            mod_ids_f = np.concatenate(mod_ids)
            if np.all([set(arr[mod_ids[i]]).issubset(set([symbols[i], "?"])) for i in range(0, len(mod_ids))]) and len(np.unique(mod_ids_f)) == len(mod_ids_f):
                val = m
                break
        total += val

    print(total)
