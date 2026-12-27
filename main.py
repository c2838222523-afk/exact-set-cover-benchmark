# Exact minimum set cover: bitmask packing-bound branch-and-bound.
# File harness (/input -> /output) with stdin/stdout fallback.
import sys
sys.setrecursionlimit(10000)
bc = int.bit_count


def prune(masks):
    """Drop duplicates and dominated sets (a subset of another set never
    helps: the superset covers at least as much for the same cost of 1)."""
    masks = sorted({m for m in masks if m}, key=bc, reverse=True)
    kept = []
    for m in masks:
        for k in kept:
            if m & k == m:
                break
        else:
            kept.append(m)
    return kept


def solve_one(U, masks):
    full = (1 << U) - 1
    union = 0
    for m in masks:
        union |= m
    if union != full:
        return -1
    masks = prune(masks)
    if masks[0] == full:
        return 1

    # Essential-element reduction: an element covered by exactly one set
    # forces that set into every cover.
    uncovered = full
    forced = 0
    while uncovered:
        counts = [0] * U
        owner = [0] * U
        for m in masks:
            x = m & uncovered
            while x:
                b = x & -x
                e = b.bit_length() - 1
                counts[e] += 1
                owner[e] = m
                x ^= b
        take = 0
        x = uncovered
        while x:
            b = x & -x
            e = b.bit_length() - 1
            if counts[e] == 1:
                take = owner[e]
                break
            x ^= b
        if not take:
            break
        forced += 1
        uncovered &= ~take
    if not uncovered:
        return forced
    if forced:
        masks = prune([m & uncovered for m in masks])
        if masks[0] == uncovered:
            return forced + 1

    elem_sets = [[] for _ in range(U)]
    conflict = [0] * U  # elements coverable together with e by one set
    for m in masks:
        x = m
        while x:
            b = x & -x
            e = b.bit_length() - 1
            elem_sets[e].append(m)
            conflict[e] |= m
            x ^= b
    # Elements sorted by ascending frequency: the first uncovered one is
    # the minimum-branching choice, and rare-first is a good packing order.
    order = sorted((e for e in range(U) if uncovered >> e & 1),
                   key=lambda e: len(elem_sets[e]))
    max_size = bc(masks[0])

    def greedy(u, first=0):
        n = 0
        if first:
            u &= ~first
            n = 1
        while u:
            best = 0
            best_gain = -1
            for m in masks:
                g = bc(m & u)
                if g > best_gain:
                    best_gain = g
                    best = m
            u &= ~best
            n += 1
        return n

    def packing(u):
        """Lower bound: greedily pack uncovered elements no two of which
        can be covered by a single set; each needs its own set."""
        n = 0
        for e in order:
            if u >> e & 1:
                n += 1
                u &= ~conflict[e]
                if not u:
                    break
        return n

    ub = greedy(uncovered)
    lb = packing(uncovered)
    # Stronger root packing: repeatedly take the element whose conflict
    # set removes the fewest remaining elements.
    u = uncovered
    strong = 0
    while u:
        best_e = -1
        best_removed = U + 1
        x = u
        while x:
            b = x & -x
            e = b.bit_length() - 1
            r = bc(conflict[e] & u)
            if r < best_removed:
                best_removed = r
                best_e = e
            x ^= b
        strong += 1
        u &= ~conflict[best_e]
    if strong > lb:
        lb = strong
    ceil_lb = -(-bc(uncovered) // max_size)
    if ceil_lb > lb:
        lb = ceil_lb
    if lb >= ub:
        return forced + ub
    # Seeded greedy restarts to close the gap from above.
    for m in masks[:10]:
        cand = greedy(uncovered, m)
        if cand < ub:
            ub = cand
            if lb >= ub:
                return forced + ub

    fail = {}  # uncovered -> largest budget already proven insufficient

    def dfs(u, left):
        if not u:
            return True
        if left == 1:
            need = bc(u)
            for m in masks:
                if bc(m) < need:
                    break
                if m & u == u:
                    return True
            return False
        if fail.get(u, -1) >= left:
            return False
        if packing(u) > left or -(-bc(u) // max_size) > left:
            fail[u] = left
            return False
        for e in order:
            if u >> e & 1:
                cands = elem_sets[e]
                break
        parts = sorted((m & u for m in cands), key=bc, reverse=True)
        tried = []
        for p in parts:
            for q in tried:
                if p & q == p:  # dominated branch
                    break
            else:
                tried.append(p)
                if dfs(u & ~p, left - 1):
                    return True
        fail[u] = left
        return False

    for k in range(lb, ub):
        if dfs(uncovered, k):
            return forced + k
    return forced + ub


def solve_bytes(raw):
    data = list(map(int, raw.split()))
    if not data:
        return b""
    pos = 1
    out = []
    append = out.append
    solve = solve_one
    for _ in range(data[0]):
        if pos >= len(data):
            break
        U = data[pos]
        M = data[pos + 1]
        pos += 2
        masks = []
        for _ in range(M):
            k = data[pos]
            pos += 1
            m = 0
            for j in range(pos, pos + k):
                m |= 1 << data[j]
            pos += k
            masks.append(m)
        append(str(solve(U, masks)))
    return ("\n".join(out) + "\n").encode()


def main():
    # make.fun program/v1 harness: one file in the input dir, answer to the
    # output dir with the same id (.in -> .out); stdin is empty there.
    # Locally (no input file) fall back to stdin/stdout for the brief sample.
    import os
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = sorted(names)[0]
        with open(os.path.join(in_dir, name), "rb") as f:
            raw = f.read()
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
            f.write(solve_bytes(raw))
    else:
        sys.stdout.buffer.write(solve_bytes(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
