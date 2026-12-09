"""0/1 Knapsack Blitz: exact fastest solver.

Reads the only file in /input, writes answers to the matching file in
/output, one maximum total value per case.

Per case it picks the cheapest exact method for the case's shape:
- everything fits: the total value;
- meet in the middle for few usable items with a huge capacity/value;
- DP over capacities, or DP over values, whichever table is smaller,
  with each item applied by a list comprehension over the table;
- a Pareto frontier merge as a fallback for anything else.

Items heavier than the capacity and items of value 0 never help and are
dropped first. When there are very many items, items sharing a weight are
trimmed to the most valuable ones that could ever be taken together.
"""

import os
from bisect import bisect_right


def solve_case(items, cap):
    """items: list of (weight, value) with 1 <= weight <= cap, value > 0."""
    total_w = 0
    total_v = 0
    for w, v in items:
        total_w += w
        total_v += v
    if total_w <= cap:
        return total_v
    n = len(items)
    if n > 2000:
        items = trim_same_weight(items, cap)
        n = len(items)
        total_v = 0
        for w, v in items:
            total_v += v
    cap_cost = n * (cap + 1)
    val_cost = n * (total_v + 1)
    if n <= 34 and cap_cost > 300000 and val_cost > 300000:
        return meet_in_middle(items, cap)
    if cap_cost <= val_cost and cap_cost <= 4000000:
        return dp_capacity(items, cap)
    if val_cost <= 4000000:
        return dp_value(items, cap, total_v)
    if n <= 40:
        return meet_in_middle(items, cap)
    return frontier(items, cap)


def trim_same_weight(items, cap):
    """Keep, per weight w, only the floor(cap / w) most valuable items:
    more than that of one weight can never be taken together."""
    by_weight = {}
    for w, v in items:
        by_weight.setdefault(w, []).append(v)
    out = []
    for w, values in by_weight.items():
        keep = cap // w
        if len(values) > keep:
            values.sort(reverse=True)
            del values[keep:]
        for v in values:
            out.append((w, v))
    return out


def dp_capacity(items, cap):
    dp = [0] * (cap + 1)
    for w, v in items:
        dp = dp[:w] + [a if a >= b + v else b + v
                       for a, b in zip(dp[w:], dp)]
    return dp[cap]


def dp_value(items, cap, total_v):
    inf = cap + 1
    dp = [inf] * (total_v + 1)
    dp[0] = 0
    for w, v in items:
        dp = dp[:v] + [a if a <= b + w else b + w
                       for a, b in zip(dp[v:], dp)]
    for x in range(total_v, -1, -1):
        if dp[x] <= cap:
            return x
    return 0


def subsets(items):
    pairs = [(0, 0)]
    for w, v in items:
        pairs += [(pw + w, pv + v) for pw, pv in pairs]
    return pairs


def meet_in_middle(items, cap):
    half = len(items) // 2
    left = subsets(items[:half])
    right = subsets(items[half:])
    right = sorted((w, v) for w, v in right if w <= cap)
    rw = []
    rv = []
    best = -1
    for w, v in right:
        if v > best:
            rw.append(w)
            rv.append(v)
            best = v
    ans = 0
    for w, v in left:
        room = cap - w
        if room < 0:
            continue
        i = bisect_right(rw, room) - 1
        cand = v + rv[i]
        if cand > ans:
            ans = cand
    return ans


def frontier(items, cap):
    fw = [0]
    fv = [0]
    for w, v in items:
        sw = [x + w for x in fw]
        sv = [y + v for y in fv]
        mw = []
        mv = []
        i = j = 0
        nf = len(fw)
        best = -1
        while i < nf or j < nf:
            if j >= nf or (i < nf and fw[i] <= sw[j]):
                cw, cv = fw[i], fv[i]
                i += 1
            else:
                cw, cv = sw[j], sv[j]
                j += 1
            if cw > cap:
                break
            if cv > best:
                if mw and mw[-1] == cw:
                    mv[-1] = cv
                else:
                    mw.append(cw)
                    mv.append(cv)
                best = cv
        fw, fv = mw, mv
    return fv[-1]


def main():
    names = os.listdir("/input")
  assert names, "one input file is required in /input"
    name = names[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    nums = iter(map(int, data.split()))
    t = next(nums, 0)
    answers = []
    for _ in range(t):
        n = next(nums)
        cap = next(nums)
        items = []
        append = items.append
        for _ in range(n):
            w = next(nums)
            v = next(nums)
            if w <= cap and v > 0:
                append((w, v))
        answers.append(str(solve_case(items, cap)) if items else "0")
    os.makedirs("/output", exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join("/output", out_name), "w") as f:
        f.write("\n".join(answers))
        if answers:
            f.write("\n")


if __name__ == "__main__":
    main()
