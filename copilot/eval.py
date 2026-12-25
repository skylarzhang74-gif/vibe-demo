import csv
from pathlib import Path

from find_usage import find_usage


def main():
    passed = 0
    total = 0
    with open("eval_questions.csv", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            total += 1
            hits = find_usage(row["name"], "..")
            # print(hits)
            # print(row)
            files = {Path(h.split(":")[0]).name for h in hits}
            if row["expected_file"] in files:
                passed += 1
                print(f"✅ {row['name']} → {row['expected_file']}")
            else:
                print(f"❌ {row['name']} 没找到 {row['expected_file']}")
    print(f"准确率：{passed}/{total} = {passed / total:.0%}")


if __name__ == "__main__":
    main()
