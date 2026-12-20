import csv

from reply import reply
from collections import Counter

APOLOGY = ("抱歉","对不起")
SOLUTION = ("退","换","补", "联系", "处理")

def check(text):
    reasons=[]
    if len(text) > 40:
        reasons.append("超过 40 字")
    if not any (w in text for w in APOLOGY):
        reasons.append("客服没道歉")
    if not any (w in text for w in SOLUTION):
        reasons.append("没有解决方案")
    return reasons

def main():
    passed = 0
    total = 0
    counts=Counter()
    with open("reviews.csv","r",encoding="utf-8") as f:
        for row in csv.DictReader(f):
            text=reply(row["review"].strip())
            total +=1
            reason=check(text)
            if reason:
                print(f"❌ {row["review"][:10]} => {reason}")
                print(f"回复： {text}")
                for r in reason:
                    counts[r] += 1
            else:
                passed += 1
                print(f"✅ {row['review'][:10]}…")
        
    print(f"\n通过率：{passed}/{total} = {passed / total:.0%}")
    print(counts.most_common())
    return passed,total,counts


if __name__=="__main__":
    p=main()