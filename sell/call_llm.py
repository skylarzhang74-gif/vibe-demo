import os
import requests


def call_llm(prompt):
    # 生成json格式的响应： ["卖点1", "卖点2", "卖点3"]
    key = os.environ["DEEPSEEK_API_KEY"]
    r = requests.post(
        "https://api.deepseek.com/chat/completions",
        headers={"AUTHORIZATION": f"Bearer {key}"},
        json={
            "model": "deepseek-chat",
            "messages": [{"role": "user", "content": prompt}],
        },
        timeout=30,
    )
    # print(r.status_code)
    # print(r.text)
    r.raise_for_status()
    return r.json()["choices"][0]["message"]["content"]


if __name__ == "__main__":
    print(call_llm("写三条卖点：棉麻衬衫，成分棉麻，售价 89 元，每条不超过 20 字。"))
