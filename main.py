import os
import sys

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    names = [n for n in os.listdir(INPUT_DIR) if n.endswith(".in")]
    if not names:
        # No batch mounted: say so instead of dying on an IndexError that
        # hides which directory was empty.
        print(f"main.py: no .in batch in {INPUT_DIR}", file=sys.stderr)
        return 1
    name = names[0]
    with open(os.path.join(INPUT_DIR, name), "rb") as f:
        data = f.read()

    nums = map(int, data.split())
    n = next(nums)
    m = next(nums)

    if n == 1:
        answer = 0
    else:
        it = nums
        edges = [(w, u, v) for u, v, w in zip(it, it, it)]
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        par = parent
        sz = size
        total = 0
        taken = 0
        need = n - 1

        for w, u, v in edges:
            if u == v:
                continue
            # find root of u, path halving
            while par[u] != u:
                par[u] = par[par[u]]
                u = par[u]
            ru = u
            # find root of v, path halving
            while par[v] != v:
                par[v] = par[par[v]]
                v = par[v]
            if ru != v:
                if sz[ru] < sz[v]:
                    ru, v = v, ru
                par[v] = ru
                sz[ru] += sz[v]
                total += w
                taken += 1
                if taken == need:
                    break

        answer = total if taken == need else -1

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, name[:-3] + ".out"), "wb") as f:
        f.write(str(answer).encode())
        f.write(b"\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
