import os
import sys


def solve_one(u, raw):
    full = (1 << u) - 1
    union = 0
    uniq = set()
    for m in raw:
        if m:
            uniq.add(m)
            union |= m
    if union != full:
        return -1
    # Drop dominated sets: a set contained in another is never needed,
    # since swapping it for the larger set can only cover more.
    ordered = sorted(uniq, key=int.bit_count, reverse=True)
    masks = []
    for m in ordered:
        for kept in masks:
            if m & ~kept == 0:
                break
        else:
            masks.append(m)
    if masks[0] == full:
        return 1

    # Neighbourhood of an element: every element sharing a set with it.
    neigh = [0] * u
    for m in masks:
        x = m
        while x:
            low = x & -x
            neigh[low.bit_length() - 1] |= m
            x ^= low
    # Renumber elements by neighbourhood size, smallest first.  Then the
    # lowest set bit of a mask is always a good packing choice, which
    # makes the packing bound inside the search both strong and cheap.
    order = sorted(range(u), key=lambda e: neigh[e].bit_count())
    pos = [0] * u
    for new, old in enumerate(order):
        pos[old] = new
    permuted = []
    for m in masks:
        nm = 0
        x = m
        while x:
            low = x & -x
            nm |= 1 << pos[low.bit_length() - 1]
            x ^= low
        permuted.append(nm)
    masks = permuted
    sizes = [m.bit_count() for m in masks]

    elem_sets = [[] for _ in range(u)]
    neigh = [0] * u
    for m in masks:
        x = m
        while x:
            low = x & -x
            e = low.bit_length() - 1
            elem_sets[e].append(m)
            neigh[e] |= m
            x ^= low
    degree = [len(s) for s in elem_sets]
    deg_order = sorted(range(u), key=lambda e: (degree[e], neigh[e].bit_count()))

    # Greedy cover with redundant sets removed: an upper bound.
    unc = full
    chosen = []
    while unc:
        best = max(masks, key=lambda m: (m & unc).bit_count())
        unc &= ~best
        chosen.append(best)
    i = 0
    while i < len(chosen):
        rest = 0
        for j, m in enumerate(chosen):
            if j != i:
                rest |= m
        if rest == full:
            chosen.pop(i)
        else:
            i += 1
    ub = len(chosen)

    # Lower bound: the largest sets together must reach u elements, and
    # a packing (elements no two sharing a set) needs one set each.
    total = 0
    lb = 0
    for s in sizes:
        total += s
        lb += 1
        if total >= u:
            break
    rem = full
    p = 0
    while rem:
        best_e = -1
        best_v = u + 1
        x = rem
        while x:
            low = x & -x
            e = low.bit_length() - 1
            v = (neigh[e] & rem).bit_count()
            if v < best_v:
                best_v = v
                best_e = e
            x ^= low
        p += 1
        rem &= ~neigh[best_e]
    if p > lb:
        lb = p
    if lb >= ub:
        return ub

    max_size = sizes[0]
    failed = {}

    # Decision search: can the uncovered mask be covered by k sets?
    def dfs(unc, k):
        if not unc:
            return True
        if k == 0:
            return False
        if k == 1:
            e = (unc & -unc).bit_length() - 1
            for m in elem_sets[e]:
                if m & unc == unc:
                    return True
            return False
        seen = failed.get(unc)
        if seen is not None and seen >= k:
            return False
        pc = unc.bit_count()
        slack = k * max_size - pc
        if slack < 0:
            failed[unc] = k
            return False
        # Packing bound.  Lowest bits first is smallest neighbourhood
        # first, thanks to the renumbering above.
        rem = unc
        p = 0
        while rem:
            p += 1
            if p > k:
                failed[unc] = k
                return False
            e = (rem & -rem).bit_length() - 1
            rem &= ~neigh[e]
        # Fresh-coverage bound: the k largest gains must reach pc, and
        # every set in a k-cover needs gain at least the threshold.
        thresh = 1
        if slack <= 3 or p >= k - 1:
            gains = sorted([(m & unc).bit_count() for m in masks], reverse=True)
            if sum(gains[:k]) < pc:
                failed[unc] = k
                return False
            thresh = pc - sum(gains[:k - 1])
            if thresh < 1:
                thresh = 1
        # Branch on an uncovered element with few covering sets: look at
        # the first few in degree order and take the fewest candidates.
        cands = None
        seen_e = 0
        for e in deg_order:
            if (unc >> e) & 1:
                cc = []
                for m in elem_sets[e]:
                    gain = m & unc
                    gc = gain.bit_count()
                    if gc >= thresh:
                        cc.append((gc, gain, m))
                if cands is None or len(cc) < len(cands):
                    cands = cc
                    if len(cc) <= 1:
                        break
                seen_e += 1
                if seen_e >= 5:
                    break
        if not cands:
            failed[unc] = k
            return False
        # Try candidates in size order, dropping any whose fresh
        # coverage another candidate already contains.
        kept_gains = []
        for _, gain, m in cands:
            for kg in kept_gains:
                if gain & ~kg == 0:
                    break
            else:
                kept_gains.append(gain)
                if dfs(unc & ~m, k - 1):
                    return True
        if failed.get(unc, -1) < k:
            failed[unc] = k
        return False

    for k in range(lb, ub):
        if dfs(full, k):
            return k
    return ub


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return b""
    t = nums[0]
    pos = 1
    out = []
    for _ in range(t):
        u = nums[pos]
        m = nums[pos + 1]
        pos += 2
        raw = []
        for _ in range(m):
            k = nums[pos]
            pos += 1
            mask = 0
            for _ in range(k):
                mask |= 1 << nums[pos]
                pos += 1
            raw.append(mask)
        out.append(str(solve_one(u, raw)))
    return ("\n".join(out) + "\n").encode()


def main():
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    name = None
    for n in names:
        if n.endswith(".in"):
            name = n
            break
    if name is None:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
        return
    with open("/input/" + name, "rb") as f:
        data = f.read()
    result = solve(data)
    out_path = "/output/" + name[:-3] + ".out"
    try:
        with open(out_path, "wb") as f:
            f.write(result)
    except OSError:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "wb") as f:
            f.write(result)


if __name__ == "__main__":
    main()
