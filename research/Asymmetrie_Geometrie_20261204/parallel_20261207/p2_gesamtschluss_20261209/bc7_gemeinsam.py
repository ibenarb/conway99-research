"""Check simultaneous common-neighbour counts of the seven supplied BC7 extensions."""
import json
from itertools import combinations
from pathlib import Path


def graph6(text):
    n = ord(text[0]) - 63
    bits = "".join(f"{ord(char)-63:06b}" for char in text[1:])
    pairs = [(u, v) for v in range(n) for u in range(v)]
    return {pair for pair, bit in zip(pairs, bits) if bit == "1"}


def check(root):
    doc = json.loads((root / "bc7_gegenbeleg_p2.json").read_bytes())
    edges = graph6((root / "q35t0.g6").read_text().splitlines()[0])
    labels = [set(row) for row in doc["labels"]]
    neighbors = [{u for u in range(21) if tuple(sorted((u, v))) in edges} for v in range(21)]
    new = {}
    for item in doc["wechsel"]:
        axis = item["achse"]
        added = [set() for _ in range(21)]
        for k, v in item["y_h"] + item["y_r"]:
            added[v].add(k)
        new[axis] = added
    assert set(new) == set(range(7))
    failures = []
    for u, v in combinations(range(21), 2):
        bound = 1 if (u,v) in edges else 2
        inner = sorted(labels[u] & labels[v])
        old = sorted(neighbors[u] & neighbors[v])
        shared = [(a,k) for a,added in new.items() for k in sorted(added[u] & added[v])]
        assert all(len(inner)+len(old)+sum(a == i for a,k in shared) <= bound for i in new)
        if len(inner)+len(old)+len(shared) > bound:
            failures.append(dict(u=u,v=v,bound=bound,inner=inner,old=old,new=shared))
    bad_pairs = []
    for a,b in combinations(sorted(new),2):
        if any(len(z["inner"])+len(z["old"])+sum(i in (a,b) for i,k in z["new"]) > z["bound"]
               for z in failures):
            bad_pairs.append([a,b])
    return {"violating_original_pairs":len(failures), "incompatible_axis_pairs":bad_pairs,
            "first_violation":failures[0] if failures else None}


if __name__ == "__main__":
    print(json.dumps(check(Path(__file__).resolve().parent),indent=2))
