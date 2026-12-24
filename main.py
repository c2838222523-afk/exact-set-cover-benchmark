import sys
sys.setrecursionlimit(10000)

def solve_one(U, masks):
    full = (1 << U) - 1
    masks = list({m for m in masks if m})
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    if full in masks:
        return 1
    # greedy upper bound
    uncovered = full
    ub = 0
    while uncovered:
        best = max(masks, key=lambda m: (m & uncovered).bit_count())
        uncovered &= ~best
        ub += 1
    max_size = max(m.bit_count() for m in masks)
    elem_sets = [[] for _ in range(U)]
    for m in masks:
        x = m
        while x:
            b = x & -x
            elem_sets[b.bit_length() - 1].append(m)
            x ^= b
    best = [ub]

    def dfs(uncovered, depth):
        if not uncovered:
            if depth < best[0]:
                best[0] = depth
            return
        # lower bound: ceil(uncovered / max set size)
        lb = -(-uncovered.bit_count() // max_size)
        if depth + lb >= best[0]:
            return
        # branch on uncovered element with fewest covering sets
        x = uncovered
        chosen = None
        while x:
            b = x & -x
            e = b.bit_length() - 1
            if chosen is None or len(elem_sets[e]) < len(elem_sets[chosen]):
                chosen = e
                if len(elem_sets[e]) == 1:
                    break
            x ^= b
        cands = sorted(elem_sets[chosen],
                       key=lambda m: (m & uncovered).bit_count(), reverse=True)
        for m in cands:
            dfs(uncovered & ~m, depth + 1)

    dfs(full, 0)
    return best[0]

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    t = next(it)
    out = []
    for _ in range(t):
        try:
            U = next(it); M = next(it)
        except StopIteration:
            break
        masks = []
        for _ in range(M):
            k = next(it, 0)
            m = 0
            for _ in range(k):
                m |= 1 << next(it)
            masks.append(m)
        out.append(str(solve_one(U, masks)))
    sys.stdout.write("\n".join(out) + "\n")

if __name__ == "__main__":
    main()
