from call_llm import call_llm

def build_reply_prompt(review):
    return f"""你是一个店铺客服。下面是一条差评，写一句得体的回复。
要求：不超过 40 字；先道歉，再给一个解决办法；不要辩解，不要反问。

差评：{review}"""

def reply(review):
    return call_llm(build_reply_prompt(review))

if __name__=="__main__":
    r=reply("衣服洗了一次就掉色，太差了。")
    print(r)