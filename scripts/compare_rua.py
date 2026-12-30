"""Compare repository links in two fixed RUA reading lists with the local project index."""
import argparse
import csv
import hashlib
import io
import re
import sys
from pathlib import Path
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
# Frozen snapshots used only for the cross-reference, independent of discovery-list freshness.
SOURCES = {
    "A": ("hushuguo/Awesome-RUA", "b5a3d50c1e13f3d44e27abc8d974fd7c3a04e80e",
          "3aa01b3b88e13588be01ea148f623e6019891f49932a4555395e20b77afb45b7"),
    "B": ("kairunwen/Awesome-Robot-Use-Agent", "b179cb1a647f6551ac66f385f6001727f24a938d",
          "dc3a991e09fa11c1f3e804b5449b233f4a2bb51cc12c2b1c1dfaaba3c81ce6c1"),
}
PATH = ROOT / "data/rua.csv"


def source_url(key):
    owner, sha, _ = SOURCES[key]
    return f"https://github.com/{owner}/blob/{sha}/README.md"


def read_source(key):
    repo, sha, digest = SOURCES[key]
    url = f"https://raw.githubusercontent.com/{repo}/{sha}/README.md"
    with urlopen(url, timeout=40) as response:
        raw = response.read(2_000_000)
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError(f"{repo} README differs from the reviewed snapshot")
    return raw.decode("utf-8")


def matches(names, texts):
    refs = {name.casefold(): {"repo": name, **dict.fromkeys(SOURCES, "")} for name in names}
    pattern = re.compile(r"https?://(?:www\.)?github\.com/([\w.-]+/[\w.-]+)(/[^)\s>\"']*)?", re.I)
    for key, text in texts.items():
        for number, line in enumerate(text.splitlines(), 1):
            for name, path in pattern.findall(line):
                slug = name.casefold().removesuffix(".git")
                # The monorepo hosts multiple studies. Keep the specific Code as Policies reference.
                if slug == "google-research/google-research" and "/code_as_policies" not in path:
                    continue
                if slug in refs:
                    if not refs[slug][key]:
                        refs[slug][key] = str(number)
    return [refs[k] for k in sorted(refs) if any(refs[k][s] for s in SOURCES)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="Write the reviewed overlap manifest")
    args = parser.parse_args()
    with (ROOT / "data/projects.csv").open(newline="", encoding="utf-8") as f:
        names = [row["repo"] for row in csv.DictReader(f)]
    rows = matches(names, {k: read_source(k) for k in SOURCES})
    data = io.StringIO(newline="")
    writer = csv.DictWriter(data, fieldnames=["repo", *SOURCES], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    raw = data.getvalue().encode()
    if args.write:
        PATH.write_bytes(raw)
    elif not PATH.exists() or PATH.read_bytes() != raw:
        sys.exit("Overlap changed. Inspect the sources and regenerate with --write.")
    print(f"{len(rows)} distinct repository names across {len(SOURCES)} pinned RUA lists.")
    for key in SOURCES:
        print(key, sum(bool(row[key]) for row in rows))


if __name__ == "__main__":
    main()
