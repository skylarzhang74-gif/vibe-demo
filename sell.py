def build_prompt(name,material,price):
    return f"""你是一个电商文案。为下面商品写 3 条卖点，每条不超过 20 字。
商品：{name}
成分：{material}
售价：{price:.2f} 元
要求：只输出 3 条，每条一行。"""

def parse_ads(text):
    return [line.strip() for line in text.splitlines() if line.strip()][:3]

if __name__== "__main__":
    prompt = build_prompt("棉麻衬衫", "棉麻", 89.0)
    print(prompt)
    parse_ads = parse_ads(prompt)
    print(parse_ads)