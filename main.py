import os


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return "-1"
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0
    if n <= 1:
        return "0"
    if m < n - 1:
        return "-1"
    # Pack each edge into one integer (weight, then u, then v; endpoints
    # are below 2^16), so sorting compares plain ints with no key function
    # and no per-edge tuple allocation.
    edges = [(w << 32) | (u << 16) | v
             for u, v, w in zip(nums[2::3], nums[3::3], nums[4::3])]
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        if u == v:
            continue
        # Find with path halving, inlined for both endpoints.
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru == rv:
            continue
        if size[ru] < size[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        size[ru] += size[rv]
        total += e >> 32
        taken += 1
        if taken == need:
            return str(total)
    return "-1"


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    answer = solve(data)
    out = "/output/" + name[:-3] + ".out" if name.endswith(".in") else "/output/" + name + ".out"
    with open(out, "w") as f:
        f.write(answer + "\n")


if __name__ == "__main__":
    main()
