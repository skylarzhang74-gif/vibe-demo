import sys
from pathlib import Path
from unicodedata import name


def find_usage(name, root):
    hits = []
    for path in Path(root).rglob("*.py"):
        if "__pycache__" in path.parts:
            continue
        for i, line in enumerate(
            path.read_text(encoding="utf-8").splitlines(), start=1
        ):
            print(f"{path}:{i}: {line.strip()}")
            if name in line:
                hits.append(f"{path}:{i}: {line.strip()}")
    return hits


if __name__ == "__main__":
    name = sys.argv[1]
    root = sys.argv[2] if len(sys.argv) > 2 else "."
    for hit in find_usage(name, root):
        print(hit)
