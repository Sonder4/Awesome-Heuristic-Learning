"""Recount seven sets of published results. Upstream code is never executed."""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import re
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / ".cache" / "evidence"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def fetch(record, offline):
    k, sha, path, digest = (record[n] for n in ("repo", "commit", "path", "sha256"))
    require(re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", k), k)
    require(re.fullmatch("(?:[a-f0-9]{40}|[a-f0-9]{64})", sha), sha)
    require(re.fullmatch("[a-f0-9]{64}", digest), digest)
    require(re.fullmatch(r"[\w./-]+", path) and ".." not in path, path)
    expected = int(record["size"])
    require(0 < expected < 10_000_000, path)
    filename = CACHE / digest
    if filename.is_file():
        raw = filename.read_bytes()
    else:
        require(not offline, "Missing cached file for " + path)
        url = f"https://raw.githubusercontent.com/{k}/{sha}/{path}"
        for attempt in range(3):
            try:
                with urlopen(url, timeout=30) as response:
                    raw = response.read(expected + 1)
                break
            except OSError:
                if attempt == 2:
                    raise
                time.sleep(2 ** attempt)
    require(len(raw) == expected and hashlib.sha256(raw).hexdigest() == digest,
            "Unexpected content for " + path)
    if not offline and not filename.exists():
        filename.write_bytes(raw)
    return (k, path), raw


def paired(a, b):
    require(set(a) == set(b), "Unmatched observations")
    return Counter((a[i], b[i]) for i in a)


def count(raw):
    def group(repo):
        return {p: d for (k, p), d in raw.items() if k == repo}

    hands = group("ImDipsy/heuristic-hands")
    data = csv.DictReader(io.StringIO(hands["results/baoding/trials.csv"].decode()))
    by = {"clock": {}, "pinky": {}}
    fields = ("seed", "dx_mm", "dy_mm", "dz_mm", "yaw_deg", "spacing_mm", "mu", "mass_g")
    for row in data:
        arm = by[row["controller"]]
        key = tuple(row[i] for i in fields)
        require(key not in arm and row["passed"] in ("0", "1"), "Bad hand row")
        arm[key] = int(row["passed"])
    a, b = by["clock"], by["pinky"]
    require(len({i[0] for i in a}) == len(a) == 512, "Duplicate hand seeds")
    diffs = paired(a, b)
    result = {"wuji": [len(a), sum(a.values()), sum(b.values()), diffs[0, 1], diffs[1, 0]]}

    data = group("HHFBM/jepa-hl")
    def index(path):
        result = {}
        for line in data[path].splitlines():
            row = json.loads(line)
            key = row["task"], row["seed"]
            require(key not in result, "Duplicate task and seed")
            result[key] = row
        return result

    base, final = index("heldout/seed.jsonl"), index("heldout/final.jsonl")
    require(base.keys() <= final.keys(), "Missing comparison cases")
    for key in base:
        for field in ("raw_start", "gains"):
            require(base[key][field] == final[key][field], "Changed starting condition")
    shifted = [k for k in base if base[k]["gains"] != [1, 1, 1]]
    result["jepa_hl"] = [len(base), sum(base[k]["passed"] for k in base),
                         sum(final[k]["passed"] for k in base), len(shifted),
                         sum(base[k]["passed"] for k in shifted),
                         sum(final[k]["passed"] for k in shifted), len(final),
                         len({tuple(row["raw_start"]) for row in final.values()})]

    scores = []
    for path, block in group("YolandaXZhu/ARISE-harness").items():
        task = json.loads(block)
        require(task["columns"] == ["seed", "success", "steps"], path)
        rows = task["results"]
        require(len(rows) == len({row[0] for row in rows}) == task["episodes"] == 500, path)
        wins = sum(int(row[1]) for row in rows)
        require(wins == task["successes"], path)
        scores.append(wins)
    result["arise"] = [len(scores), len(scores) * 500, sum(scores), scores.count(500)]

    piper = []
    for path, block in group("LIHUA919/piper-heuristics").items():
        rows = json.loads(block)
        require(len({r["seed"] for r in rows}) == len(rows) == 500, path)
        piper.extend(rows)
    result["piper"] = [len(piper), sum(row["passed"] for row in piper)]

    episodes = json.loads(group("brian-muen/2265")["benchmark/results/confirm.json"])["episodes"]
    require(len(episodes) == len({(x["task"], x["seed"]) for x in episodes}), "Duplicates")
    losses = sorted(row["task"] for row in episodes if not row["success"])
    result["2265"] = [len(episodes), sum(row["success"] for row in episodes), losses]

    wave = group("tonyzhu163/robodojo-hl")
    prefix = "benchmark/wave/"
    val = json.loads(wave[prefix + "validation-prefix.json"])
    dev = json.loads(wave[prefix + "development/panel.json"])
    tasks, successes = set(), []
    for part in dev:
        require(part["policy"] == val["policy"], "Mismatched policy identifier")
        require(part["seed"] == 0 and val["seed"] == 1, "Changed split")
        for task in part["tasks"]:
            name = task["task"]
            require(name not in tasks, "Duplicate task " + name)
            tasks.add(name)
            content = wave[prefix + f"development/{name}.json"]
            require(hashlib.sha256(content).hexdigest() == task["result_sha256"], name)
            details = json.loads(content)["details"]
            require(len(details) == 3, name)
            successes.extend(trial["success"] for trial in details.values())
    result["robodojo"] = [len(tasks), len(successes), sum(successes),
                          val["all_tasks"]["episodes"], val["all_tasks"]["successes"]]

    pen = group("Chrisbryan17/pen-spin-robustness-evaluation")
    modes = ("baseline", "ramp_4", "feedback_0.15")
    def saturation(path, condition, n):
        trial = {mode: {} for mode in modes}
        for line in pen[path].splitlines():
            row = json.loads(line)
            if row["cond"] != condition:
                continue
            samples = trial[row["mode"]]
            require(row["seed"] not in samples and isinstance(row["passed"], bool), path)
            samples[row["seed"]] = row["passed"]
        keys = set(trial["baseline"])
        require(len(keys) == n and all(set(t) == keys for t in trial.values()), path)
        return keys, [n] + [sum(trial[mode].values()) for mode in modes]

    first, a = saturation("disturbance_bank.jsonl", "limited", 64)
    second, b = saturation("force_confirm_bank.jsonl", "limited", 64)
    low, c = saturation("force_sweep_bank.jsonl", "limited_0.75", 32)
    high, d = saturation("force_sweep_bank.jsonl", "limited_1.25", 32)
    require(not first & second and low == high and not (first | second) & low,
            "Unexpected trial overlap in torque-limit comparisons")
    result["pen"] = [a, b, c, d]
    return result


EXPECTED = {
    "wuji": [512, 489, 505, 16, 0],
    "jepa_hl": [500, 287, 500, 400, 187, 400, 5000, 4000],
    "arise": [54, 27000, 26818, 24],
    "piper": [2500, 2500],
    "2265": [3500, 3498, ["airpods_insertion", "jepa_perturbation"]],
    "robodojo": [42, 126, 65, 126, 47],
    "pen": [[64, 10, 57, 52], [64, 9, 57, 50], [32, 0, 0, 0], [32, 29, 30, 29]],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true", help="Only use the local cache")
    args = parser.parse_args()
    if not args.offline:
        CACHE.mkdir(parents=True, exist_ok=True)
    with (ROOT / "data/checks.csv").open(encoding="utf-8", newline="") as file:
        records = list(csv.DictReader(file))
    with ThreadPoolExecutor(max_workers=3) as pool:
        raw = dict(pool.map(lambda row: fetch(row, args.offline), records))
    require(len(raw) == len(records), "Duplicate manifest entry")
    values = count(raw)
    print(json.dumps(values, indent=2))
    require(values == EXPECTED, "Counts differ from the documented snapshot")
    print(f"OK — verified {len(raw)} pinned data files. No simulations run.")


if __name__ == "__main__":
    main()
