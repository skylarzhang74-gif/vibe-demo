from sell import build_prompt,parse_ads
from call_llm import call_llm

prompt= build_prompt("棉麻衬衫", "棉麻", 89.0)
text=call_llm(prompt)
print(parse_ads(text))

with open("ads.txt","w",encoding="utf-8") as f:
    f.write(text)