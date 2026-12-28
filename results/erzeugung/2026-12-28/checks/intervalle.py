"""Consistency check of the four recorded parts, not a graph enumerator."""
from ast import literal_eval
from collections import Counter
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def lines(name):
    return Path(__file__).with_name(name).read_text(encoding="utf-8-sig").splitlines()


log = lines("DuoSummaryHKT.log")
slices = lines("DuoSlices.txt") + lines("DuoTSlices.txt")
rows = [s.split() for s in log if s.startswith("INTERVAL ")]
assert len(slices) == len(rows) == 69
parts = {s.split()[1]: literal_eval(s.split(" ", 2)[2])
         for s in log if s.startswith("PART ")}
totals, = [literal_eval(s[6:]) for s in log if s.startswith("TOTAL ")]
labels = ("alive", "cells", "seven", "pair", "exact", "left", "last")
counts = Counter()
seen = {group: Counter() for group in parts}
for cut, row in zip(slices, rows):
    tag, group, offset, count, lists, masks, cells, size = cut.split()
    counts[group] += 1
    assert tag == row[1] == group + "s" + str(counts[group])
    assert len(row) == 10 and int(offset) == seen[group]["alive"]
    assert int(count) > 0 and [count, cells] == row[2:4]
    assert int(size) == 8 * int(count) + int(lists) + 2 * int(cells)
    values = dict(zip(labels, map(int, row[2:9])))
    assert min(values.values()) >= 0
    assert values["seven"] >= values["pair"] >= values["exact"] >= values["left"]
    seen[group].update(values)
assert counts == {"H": 4, "H2": 14, "K": 24, "T": 27}
assert set(parts) == set(counts)
for group, recorded in parts.items():
    assert all(seen[group][k] == recorded[k] for k in labels)
    assert recorded["stars"] == int(group in ("K", "T"))
    assert recorded["projected"] >= recorded["alive"]
    print(group, counts[group], recorded["alive"], recorded["seven"], recorded["left"])
assert sum((Counter(part) for part in parts.values()), Counter()) == Counter(totals)
assert (totals["projected"], totals["masks"]) == (101337346, 13919197283)
assert (totals["alive"], totals["cells"]) == (98554938, 12754104616)
assert [totals[k] for k in ("seven", "pair", "exact", "stars", "left", "last")] == [
    14977396, 1245553, 915964, 2, 0, 0]
assert lines("DuoProofHKT.log")[-1].split()[:3] == ["COMPLETE", "0", "0"]
print("PASS 69 intervals on the filtered lists. Source generation and filters not replayed.")
