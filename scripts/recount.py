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


def jepa_rounds(data):
    """Match published trials without importing or executing a controller."""
    def indexed(rows):
        result = {}
        for row in rows:
            key = row["task"], row["seed"]
            require(key not in result, "Duplicate task and seed")
            scored = row["last10"] == [1] * 10 and not row["error"] and row["peak"] <= 50
            require(row["passed"] == scored, f"Unexpected outcome flag at {key}")
            if row["task"] == "push" and row["passed"]:
                require(row["jump_mm"] >= 1, f"Missing push at {key}")
            result[key] = row
        return result

    def comparisons(old, new):
        """Return pairs, old wins, new wins, recoveries and regressions, in that order."""
        require(old.keys() <= new.keys(), "Missing comparison cases")
        for key, row in old.items():
            for field in ("raw_start", "fixed", "gains", "push", "at", "force"):
                require(row[field] == new[key][field], f"Changed {field} at {key}")
        outcomes = Counter((row["passed"], new[k]["passed"]) for k, row in old.items())
        return [len(old), sum(row["passed"] for row in old.values()),
                sum(new[k]["passed"] for k in old), outcomes[False, True], outcomes[True, False]]

    def read_round(name):
        ranking = json.loads(data[f"{name}/ranking.json"])
        logs = {}
        for tag, record in ranking["results"].items():
            raw = data[f"{name}/{tag}.jsonl"]
            require(hashlib.sha256(raw).hexdigest() == record["log_sha"], f"Log mismatch in {name}")
            logs[tag] = indexed(map(json.loads, raw.splitlines()))
            require(Counter(t for t, _ in logs[tag]) ==
                    {task: record["n"] for task in record["wins"]}, f"Unexpected task counts in {name}")
            wins = Counter(task for (task, _), row in logs[tag].items() if row["passed"])
            require(wins == Counter(record["wins"]) and sum(wins.values()) == record["total"],
                    f"Unexpected ranking in {name}/{tag}")
        require(ranking["sha256"] == ranking["results"][ranking["selected"]]["sha256"],
                f"Selected program digest mismatch in {name}")
        if name != "heldout":
            require(all(r.keys() == logs["parent"].keys() for r in logs.values()), name)
            def priority(tag):
                record = ranking["results"][tag]
                return min(record["wins"].values()), record["total"], -record["bytes"]
            require(max(logs, key=priority) == ranking["selected"], f"Unexpected choice in {name}")
        return ranking, logs

    first, a = read_round("round1")
    second, b = read_round("round2")
    test, heldout = read_round("heldout")
    require(first["selected"] == "W" and second["selected"] == "U", "Changed selection")
    require(first["results"]["W"]["sha256"] == second["results"]["parent"]["sha256"] and
            first["results"]["parent"]["sha256"] == test["results"]["seed"]["sha256"] and
            second["results"]["U"]["sha256"] == test["results"]["final"]["sha256"],
            "Program identity mismatch across rounds")
    hard = {}
    for filename, raw in data.items():
        if filename.startswith("round2/U/fit/") and "-hard-" in filename:
            log = json.loads(raw)
            tag = filename.rsplit("/", 1)[1].split("-")[0]
            require(tag not in hard, "Duplicate development variant")
            require(hashlib.sha256(log["source"].encode()).hexdigest() == log["sha"],
                    "Source digest mismatch in development record")
            if tag in {"start", "c"}:
                expected = first["sha256"] if tag == "start" else second["sha256"]
                require(log["sha"] == expected, "Development policy mismatch")
            hard[tag] = indexed(log["rows"])
    require(all(r.keys() == hard["start"].keys() for r in hard.values()), "Unmatched hard cases")
    base, final = heldout["seed"], heldout["final"]
    require(not (set(a["parent"]) | set(b["parent"]) | set(hard["start"])) & set(final),
            "Repeated development case in final log")
    require(len(hard["start"].keys() & a["parent"].keys()) == 2, "Unexpected replay overlap")
    shifted = {k: v for k, v in base.items() if v["gains"] != [1, 1, 1]}
    letters = {k[1]: v for k, v in base.items() if k[0] == "jepa"}
    pushes = {k[1]: v for k, v in base.items() if k[0] == "push"}
    require(letters.keys() == pushes.keys(), "Unmatched letter trials")
    for seed, row in letters.items():
        require(all(row[f] == pushes[seed][f] for f in ("raw_start", "fixed", "gains")),
                "Different letter layouts or camera gains")
    paired_letters = paired({k: r["passed"] for k, r in letters.items()},
                            {k: r["passed"] for k, r in pushes.items()})
    return {
        "round1_W": comparisons(a["parent"], a["W"]),
        "difficult_development": [sum(r["passed"] for r in hard["start"].values())] +
            [comparisons(hard["start"], hard[k])[2] for k in ("a", "b", "c")],
        "difficult_trials_and_seeds": [len(hard["start"]), len({k[1] for k in hard["start"]})],
        "round2_successes": {k: comparisons(b["parent"], rows)[2] for k, rows in b.items()},
        "round2_bytes": [second["results"][k]["bytes"] for k in ("parent", "U")],
        "test_paired": comparisons(base, final),
        "test_shifted": comparisons(shifted, final),
        "test_original_gain": comparisons({k: v for k, v in base.items() if k not in shifted}, final),
        "test_rows_and_start_vectors": [len(final), len({tuple(r["raw_start"]) for r in final.values()})],
        "paired_start_vectors": len({tuple(r["raw_start"]) for r in base.values()}),
        "letters_both_fail_both_pass": [paired_letters[False, False], paired_letters[True, True]],
    }


def count(raw, *, public_only=False):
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

    result["jepa_hl"] = jepa_rounds(group("HHFBM/jepa-hl"))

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

    if not public_only:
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
        delta = paired(trial["baseline"], trial["ramp_4"])
        return keys, [n] + [sum(trial[mode].values()) for mode in modes], [delta[False, True], delta[True, False]]

    first, a, _ = saturation("disturbance_bank.jsonl", "limited", 64)
    second, b, confirms = saturation("force_confirm_bank.jsonl", "limited", 64)
    low, c, _ = saturation("force_sweep_bank.jsonl", "limited_0.75", 32)
    high, d, _ = saturation("force_sweep_bank.jsonl", "limited_1.25", 32)
    require(not first & second and low == high and not (first | second) & low,
            "Unexpected trial overlap in torque-limit comparisons")
    result["pen"] = [a, b, c, d]
    _, taps, switches = saturation("disturbance_bank.jsonl", "tap", 64)
    result["smoothing"] = {"confirmation_flips": confirms, "tap_counts": taps, "tap_flips": switches}
    return result


EXPECTED = {
    "wuji": [512, 489, 505, 16, 0],
    "jepa_hl": {
        "round1_W": [120, 70, 118, 49, 1],
        "difficult_development": [5, 7, 10, 10],
        "difficult_trials_and_seeds": [10, 9],
        "round2_successes": {"parent": 200, "R": 200, "S": 200, "T": 200, "U": 200},
        "round2_bytes": [4913, 4856],
        "test_paired": [500, 287, 500, 213, 0],
        "test_shifted": [400, 187, 400, 213, 0],
        "test_original_gain": [100, 100, 100, 0, 0],
        "test_rows_and_start_vectors": [5000, 4000],
        "paired_start_vectors": 400,
        "letters_both_fail_both_pass": [69, 31],
    },
    "arise": [54, 27000, 26818, 24],
    "piper": [2500, 2500],
    "2265": [3500, 3498, ["airpods_insertion", "jepa_perturbation"]],
    "robodojo": [42, 126, 65, 126, 47],
    "smoothing": {"confirmation_flips": [48, 0], "tap_counts": [64, 59, 56, 60], "tap_flips": [1, 4]},
    "pen": [[64, 10, 57, 52], [64, 9, 57, 50], [32, 0, 0, 0], [32, 29, 30, 29]],
}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline", action="store_true", help="Only use the local cache")
    parser.add_argument("--public-only", action="store_true",
                        help="Check the six public groups, excluding the unavailable RoboDojo HL source")
    args = parser.parse_args()
    if not args.offline:
        CACHE.mkdir(parents=True, exist_ok=True)
    with (ROOT / "data/checks.csv").open(encoding="utf-8", newline="") as file:
        records = list(csv.DictReader(file))
    expected = EXPECTED.copy()
    historical = [r for r in records if r["repo"] == "tonyzhu163/robodojo-hl"]
    require(len(historical) == 44, "Changed historical manifest")
    if args.public_only:
        records = [r for r in records if r["repo"] != "tonyzhu163/robodojo-hl"]
        expected.pop("robodojo")
        print(f"Public subset — skipping {len(historical)} unavailable RoboDojo HL paths.")
    elif any(not (CACHE / r["sha256"]).is_file() for r in historical):
        parser.error("RoboDojo HL was unavailable at review. Use --public-only for the six accessible groups "
                     "or supply the complete previously downloaded cache for all seven.")
    with ThreadPoolExecutor(max_workers=3) as pool:
        raw = dict(pool.map(lambda row: fetch(row, args.offline), records))
    require(len(raw) == len(records), "Duplicate manifest entry")
    values = count(raw, public_only=args.public_only)
    print(json.dumps(values, indent=2))
    require(values == expected, "Counts differ from the documented snapshot")
    print(f"OK — verified {len(raw)} pinned data files. No simulations run.")


if __name__ == "__main__":
    main()
