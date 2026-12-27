"""Complete the finite verification for the signature (2,2,2,m).

This script uses Python's standard library. Pass --gap to run GAP
in a new temporary directory, or give it mixed-groups.jsonl from
the companion GAP script. The GAP stage constructs universal finite
presentations from the transitive permutation actions. This stage
examines the remaining central quotients and tests necessary conditions
on the three images of the inertia involutions.
"""
from collections import Counter
import argparse
import json
from pathlib import Path
import subprocess
import tempfile

seen = set()
totals = Counter()


def require(condition, description):
    if not condition:
        raise ValueError(description)


def quotient(graph, table, involution):
    """Right Cayley graph modulo a central involution, in BFS order."""
    representative = [min(i, row[involution]) for i, row in enumerate(table)]
    index = {0: 0}
    queue = [0]
    result = []
    for source in queue:
        for target in graph[source]:
            vertex = representative[target]
            if vertex not in index:
                index[vertex] = len(queue)
                queue.append(vertex)
            result.append(index[vertex])
    require(2 * len(queue) == len(graph), "wrong quotient order")
    return tuple(result)


def visit(k, flat):
    if (k, flat) in seen:
        return
    seen.add((k, flat))
    require(len(flat) % 3 == 0, "expected three generators")
    if flat[:3] != (1, 2, 3):
        # A missing or repeated generator cannot be restored by quotient.
        return
    graph = [flat[i:i+3] for i in range(0, len(flat), 3)]
    n = len(graph)
    elements = range(n)
    totals[k, n] += 1
    paths = [None]
    for i, neighbours in enumerate(graph):
        for j, target in enumerate(neighbours):
            require(0 <= target < n and graph[target][j] == i,
                    "the graph is not involutory")
            if target == len(paths):
                paths.append((i, j))
    require(len(paths) == n, "the graph was not given in BFS order")

    # Vertex zero is the identity. Each row follows the chosen paths
    # from an arbitrary starting element, giving the full group table.
    table = []
    for i in elements:
        row = [i]
        for prefix, step in paths[1:]:
            row.append(graph[row[prefix]][step])
        table.append(row)
    M = table
    centre = [i for i in elements if all(M[i][j] == M[j][i]
                                          for j in (1, 2, 3))]
    if n in (512, 1024):
        # Every nontrivial normal subgroup in a finite 2-group meets
        # the centre in an involution. Iterate until order 256.
        for h in centre:
            if h and M[h][h] == 0:
                visit(k, quotient(graph, table, h))

    inverse = [row.index(0) for row in M]

    def conjugates(g):
        return {M[M[h][g]][inverse[h]] for h in elements}

    def order(g):
        result = 1
        h = g
        while h:
            result += 1
            h = M[h][g]
        return result

    x, y, z = 1, 2, 3
    r = M[M[x][y]][z]
    u = M[r][r]
    if order(r) != 4 or len(conjugates(x)) != k:
        return
    sizes = {v: len(conjugates(v)) for v in (x, y, z, u)}
    possible = []
    if k == 8:
        if sizes[u] == 2:
            possible.append("one")
        if sizes[y] == 8:
            possible += ["two", "pair"]
    elif k == 12 and (sizes[y], sizes[u]) in ((12, 3), (24, 2)):
        possible.append("two and square")
    if not possible:
        return
    totals["eligible", k] += 1

    forbidden = set.union({0}, *(conjugates(g) for g in
                                  (x, y, z, u, r, inverse[r])))
    allowed = [i for i in elements if i not in forbidden and M[i][i] == 0]
    for i in allowed:
        sizes[i] = len(conjugates(i))
    for c in centre:
        if c not in allowed:
            continue
        for mode in possible:
            # Compose phi with an inner automorphism so its first
            # value is exactly c times the matched inertia generator.
            pair = mode == "pair"
            one = mode == "one"
            high = one or mode == "two and square"
            a = M[c][y if pair else x]
            if a in forbidden:
                continue
            second = allowed if one else conjugates(M[c][x if pair else y])
            for b in second:
                if b in forbidden or sizes[b] != sizes[y]:
                    continue
                if order(M[a][b]) != order(M[x][y]):
                    continue
                for d in allowed:
                    if sizes[d] != sizes[z]:
                        continue
                    if order(M[a][d]) != order(M[x][z]):
                        continue
                    if order(M[b][d]) != order(M[y][z]):
                        continue
                    image_r = M[M[a][b]][d]
                    if order(image_r) != 4:
                        continue
                    v = M[image_r][image_r]
                    if v in forbidden:
                        continue
                    if high and M[c][v] not in conjugates(u):
                        continue
                    raise ValueError(("unexcluded candidate", k, n, mode,
                                      c, a, b, d))


def verify(path):
    raw = Counter()
    for line in path.read_text().splitlines():
        k, flat = json.loads(line)
        raw[k, len(flat)//3] += 1
        visit(k, tuple(flat))
    print("Ordered presentations", sorted(raw.items()))
    print("Groups including quotients", totals)
    require(raw == Counter({(8, 256): 26, (8, 512): 12,
                            (8, 1024): 1, (12, 384): 48}),
            "unexpected universal presentation counts")
    require(totals == Counter({(8, 256): 51, (8, 512): 15,
                               (8, 1024): 1, (12, 384): 48,
                               ("eligible", 8): 18, ("eligible", 12): 8}),
            "unexpected quotient or signature counts")
    print("No candidate passes the inertia and product-order tests.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("file", nargs="?", type=Path)
    parser.add_argument("--gap", nargs="?", const="gap")
    parser.add_argument("--gap-root")
    args = parser.parse_args()
    if args.gap:
        gap_file = Path(__file__).resolve().with_suffix(".g")
        command = [args.gap, "-q", "-A", "-T", "-r"]
        if args.gap_root:
            command += ["-l", args.gap_root]
        command.append(str(gap_file))
        with tempfile.TemporaryDirectory() as tmp:
            result = subprocess.run(command, cwd=tmp, check=True, text=True,
                                    capture_output=True)
            print(result.stdout)
            if result.stderr:
                print(result.stderr)
            require("GAP CHECK PASSED" in result.stdout and
                    "Error," not in result.stdout + result.stderr,
                    "GAP stage failed or was interrupted")
            verify(Path(tmp) / "mixed-groups.jsonl")
    elif args.file:
        verify(args.file)
    else:
        parser.error("provide --gap or a JSON lines file")
