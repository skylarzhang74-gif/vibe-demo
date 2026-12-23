import json

from call_llm import call_llm
def build_prompt(name, material, price):
    return f"""你是一个电商文案。为下面商品写 3 条卖点，每条不超过 20 字。
商品：{name}
成分：{material}
售价：{price:.2f} 元
只输出一个 JSON 数组，例如 ["卖点1", "卖点2", "卖点3"]。
不要输出任何其他文字。"""

def parse_ads(text):
    return [line.strip() for line in text.splitlines() if line.strip()][:3]

def parse_ads_json(text):
    return json.loads(text)

if __name__== "__main__":
    prompt = build_prompt("棉麻衬衫", "棉麻", 89.0)
    text = call_llm(prompt)
    print(prompt)
    print(text)
    parse_ads = parse_ads_json(text)
    print(parse_ads)