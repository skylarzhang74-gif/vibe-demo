from sell import build_prompt,parse_ads
from call_llm import call_llm
import csv

def gen_ads_all():
    results=[]
    with open("../products.csv",encoding='utf-8') as f:
        for row in csv.DictReader(f):
            name = row['name']
            material=row['material']
            price=float(row["price"])
            prompt= build_prompt(name, material, price)
            text = call_llm(prompt)
            results.append((name,parse_ads(text)))
    return results

if __name__ == "__main__":
    result=gen_ads_all()
    for name,ads in result:
        print(f"== {name} ==")
        for a in ads:
            print(a)


# prompt= build_prompt(name, "棉麻", 89.0)
# text=call_llm(prompt)
# print(parse_ads(text))

# with open("ads.txt","w",encoding="utf-8") as f:
#     f.write(text)