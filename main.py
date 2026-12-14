import os

BITS = [1 << i for i in range(40)]


def cover_bound(adj, mask, limit, start=-1):
    # Greedy clique cover of mask: an independent set takes at most one
    # vertex from each clique, so the clique count bounds its size.
    # Stop early once the bound can no longer prune. The first clique
    # starts at a vertex of most neighbours, which tends to grow larger.
    count = 0
    while mask:
        count += 1
        if count > limit:
            return count
        if start >= 0:
            bit = BITS[start]
            start = -1
        else:
            bit = mask & -mask
        mask ^= bit
        cand = mask & adj[bit.bit_length() - 1]
        while cand:
            bit = cand & -cand
            cand ^= bit
            mask ^= bit
            cand &= adj[bit.bit_length() - 1]
    return count


def greedy_alpha(adj, mask):
    # Lower bound: repeatedly take a vertex of least degree left.
    taken = 0
    while mask:
        rest = mask
        best_deg = 99
        best_bit = 0
        best_adj = 0
        while rest:
            bit = rest & -rest
            rest ^= bit
            nbrs = adj[bit.bit_length() - 1] & mask
            deg = nbrs.bit_count()
            if deg < best_deg:
                best_deg = deg
                best_bit = bit
                best_adj = nbrs
                if deg <= 1:
                    break
        taken += 1
        mask &= ~(best_adj | best_bit)
    return taken


def alpha(adj, mask):
    # Exact maximum independent set size of the subgraph induced by mask,
    # by branch and bound over vertex bitmasks.
    best = greedy_alpha(adj, mask)

    def search(mask, cur):
        nonlocal best
        if not mask:
            if cur > best:
                best = cur
            return
        while True:
            rest = mask
            max_deg = -1
            max_v = 0
            leaf = -1
            leaf_nbrs = 0
            while rest:
                bit = rest & -rest
                rest ^= bit
                v = bit.bit_length() - 1
                nbrs = adj[v] & mask
                deg = nbrs.bit_count()
                if deg <= 1:
                    leaf = v
                    leaf_nbrs = nbrs
                    break
                if deg == 2 and leaf < 0:
                    # A degree-2 vertex whose neighbours are adjacent can
                    # always be taken: any optimum using a neighbour can
                    # swap that neighbour for this vertex.
                    a_bit = nbrs & -nbrs
                    if adj[a_bit.bit_length() - 1] & (nbrs ^ a_bit):
                        leaf = v
                        leaf_nbrs = nbrs
                        break
                if deg > max_deg:
                    max_deg = deg
                    max_v = v
            if leaf < 0:
                break
            # Some maximum independent set contains a leaf (or isolated
            # vertex, or the triangle vertex above): take it and drop it
            # together with its neighbours.
            cur += 1
            mask &= ~(leaf_nbrs | BITS[leaf])
            if not mask:
                if cur > best:
                    best = cur
                return
        if cur + mask.bit_count() <= best:
            return
        if cur + cover_bound(adj, mask, best - cur, max_v) <= best:
            return
        bit = BITS[max_v]
        # Branch on a vertex of most neighbours: leave it out, or take it
        # (which also drops every neighbour).
        search(mask ^ bit, cur)
        search(mask & ~(adj[max_v] | bit), cur + 1)

    search(mask, 0)
    return best


def solve_graph(adj):
    active = 0
    for i, nbrs in enumerate(adj):
        if nbrs:
            active |= BITS[i]
    total = 0
    rest = active
    while rest:
        seed = rest & -rest
        comp = seed
        frontier = seed
        while frontier:
            nxt = 0
            f = frontier
            while f:
                bit = f & -f
                f ^= bit
                nxt |= adj[bit.bit_length() - 1]
            frontier = nxt & rest & ~comp
            comp |= frontier
        rest ^= comp
        # Minimum vertex cover = vertices outside a maximum independent set.
        total += comp.bit_count() - alpha(adj, comp)
    return total


def main():
    in_dir = os.environ.get("INPUT_DIR", "/input")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        nxt = iter(map(int, fh.read().split())).__next__
    answers = []
    for _ in range(nxt()):
        n = nxt()
        m = nxt()
        adj = [0] * n
        for _ in range(m):
            u = nxt()
            v = nxt()
            adj[u] |= BITS[v]
            adj[v] |= BITS[u]
        answers.append(str(solve_graph(adj)))
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    try:
        fh = open(os.path.join(out_dir, out_name), "w")
    except FileNotFoundError:
        os.makedirs(out_dir, exist_ok=True)
        fh = open(os.path.join(out_dir, out_name), "w")
    with fh:
        fh.write("\n".join(answers) + "\n")


main()
