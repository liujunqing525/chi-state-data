"""One synthetic batch. The caller supplies the access decision."""
from itertools import product
from pathlib import Path
import json


def decide(access, reports, goal):
    if access == "deny":
        return {"label": "REFUSE"}
    if access == "unknown":
        return {"label": "HOLD", "reason": "access_pending"}
    if access != "allow" or not isinstance(reports, list):
        raise ValueError("invalid context")
    if (type(goal) is not list or len(goal) != 2 or goal[0] not in ("ge", "eq")
            or type(goal[1]) is not int or not 0 <= goal[1] <= 5):
        raise ValueError("invalid goal")
    for row in reports:
        if (type(row) is not list or len(row) != 4 or type(row[0]) is not int
                or row[0] < 0 or any(x is not None and
                (type(x) is not int or not 0 <= x <= 5) for x in row[1:])):
            raise ValueError("invalid report")
    rev = max((row[0] for row in reports), default=None)
    choices = [set(range(6)) for _ in range(3)]
    for version, *counts in reports:
        if version == rev:
            for field, value in zip(choices, counts):
                if value is not None:
                    field.intersection_update([value])
    witness = {}
    for printed, spoiled, delivered in product(*map(sorted, choices)):
        left = printed - spoiled - delivered
        if left < 0:
            continue
        ok = left >= goal[1] if goal[0] == "ge" else left == goal[1]
        witness.setdefault("YES" if ok else "NO", [printed, spoiled, delivered, left])
    label = ("CONFLICT", next(iter(witness), None), "HOLD")[len(witness)]
    return dict(label=label, revision=rev, goal=goal.copy(), examples=witness)


if __name__ == "__main__":
    data = json.loads(Path(__file__).with_name("batch.json").read_text())
    for question in data["questions"]:
        print(json.dumps(decide("allow", data["reports"], question)))
