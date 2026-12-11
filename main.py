import os

INPUT_DIR = "/input"
OUTPUT_DIR = "/output"


def main():
    name = os.listdir(INPUT_DIR)[0]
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
        total = 0
        taken = 0
        need = n - 1

        for w, u, v in edges:
            if u == v:
                continue
            # find root of u, path halving
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            ru = u
            # find root of v, path halving
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if ru != v:
                if size[ru] < size[v]:
                    ru, v = v, ru
                parent[v] = ru
                size[ru] += size[v]
                total += w
                taken += 1
                if taken == need:
                    break

        answer = total if taken == need else -1

    with open(os.path.join(OUTPUT_DIR, name[:-3] + ".out"), "wb") as f:
        f.write(str(answer).encode())
        f.write(b"\n")


if __name__ == "__main__":
    main()
