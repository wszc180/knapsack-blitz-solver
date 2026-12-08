"""0/1 Knapsack Blitz solver (Python 3.13, standard library only).

Reads one batch from /input/<id>.in (the only file in /input) and writes one
answer line per case to /output/<id>.out.  Method per case, chosen by the
bound the case meets (rules guarantee at least one holds):

  * every usable item fits  -> sum of values
  * n <= 30                 -> meet in the middle
  * n * W small             -> DP over capacities (slice/map, no Python loop)
  * n * sum(values) small   -> DP over values (min weight per value)
"""
import os
from bisect import bisect_right
from itertools import repeat
from operator import add

INF = 10 ** 19


def dp_weight(items, W):
    """items: list of (w, v); returns max value with total weight <= W."""
    dp = [0] * (W + 1)
    for w, v in items:
        # dp[c] = max(dp[c], dp[c-w] + v) for c >= w, vectorised via map
        dp[w:] = list(map(max, dp[w:],
                          map(add, dp[:W + 1 - w], repeat(v))))
    return dp[W]


def dp_value(items, sum_v, W):
    """dp[x] = min weight achieving value x; answer = largest x with dp[x] <= W."""
    dp = [INF] * (sum_v + 1)
    dp[0] = 0
    for w, v in items:
        dp[v:] = list(map(min, dp[v:],
                          map(add, dp[:sum_v + 1 - v], repeat(w))))
    for val in range(sum_v, -1, -1):
        if dp[val] <= W:
            return val
    return 0


def _subsets(part, W):
    res = [(0, 0)]
    for w, v in part:
        res += [(sw + w, sv + v) for sw, sv in res if sw + w <= W]
    return res


def mitm(items, W):
    n = len(items)
    half = n // 2
    left = _subsets(items[:half], W)
    left.sort()
    # prune dominated pairs: keep strictly increasing values
    pruned_w = []
    pruned_v = []
    best = -1
    for w, v in left:
        if v > best:
            pruned_w.append(w)
            pruned_v.append(v)
            best = v
    ans = 0
    for w, v in _subsets(items[half:], W):
        i = bisect_right(pruned_w, W - w) - 1
        if i >= 0:
            tot = v + pruned_v[i]
            if tot > ans:
                ans = tot
    return ans


def pareto(items, W):
    """Exact sparse-DP fallback (only for inputs meeting none of the four
    bounds, which the rules guarantee never happens)."""
    front = [(0, 0)]
    for w, v in items:
        new = [(fw + w, fv + v) for fw, fv in front if fw + w <= W]
        merged = sorted(front + new)
        pruned = []
        best = -1
        for fw, fv in merged:
            if fv > best:
                pruned.append((fw, fv))
                best = fv
        front = pruned
    return front[-1][1]


def solve_case(items, W):
    """items: usable (w <= W), value > 0. Returns max total value."""
    n = len(items)
    if n == 0:
        return 0
    tot_w = 0
    tot_v = 0
    for w, v in items:
        tot_w += w
        tot_v += v
    if tot_w <= W:
        return tot_v
    if n <= 30:
        return mitm(items, W)
    cost_w = n * W
    cost_v = n * tot_v
    # Only take a DP route its bound actually allows (n*W<=2e6 bounds W too,
    # since n>=1; n*tot_v<=2e6 bounds the value table). Otherwise the input
    # meets none of the four guaranteed bounds: fall back to exact Pareto.
    if cost_w <= 2_000_000 and cost_w <= cost_v:
        return dp_weight(items, W)
    if cost_v <= 2_000_000:
        return dp_value(items, tot_v, W)
    return pareto(items, W)


def main():
    in_dir = os.environ.get("MF_INPUT_DIR", "/input")
    out_dir = os.environ.get("MF_OUTPUT_DIR", "/output")
    names = sorted(os.listdir(in_dir))
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    p = 0
    t = nums[0]
    p = 1
    out = []
    for _ in range(t):
        n = nums[p]
        W = nums[p + 1]
        p += 2
        items = []
        for _ in range(n):
            w = nums[p]
            v = nums[p + 1]
            p += 2
            if w <= W and v > 0:
                items.append((w, v))
        out.append(str(solve_case(items, W)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(out))
        f.write("\n")


if __name__ == "__main__":
    main()
