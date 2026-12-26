import gen_ads


def test_gen_ads_all(monkeypatch):
    monkeypatch.setattr(
        gen_ads, "call_llm", lambda prompt: '["卖点1", "卖点2", "卖点3"]'
    )
    result = gen_ads.gen_ads_all()
    print(result)
    assert len(result) == 3
    assert result[0][1] == ["卖点1", "卖点2", "卖点3"]
    assert result[0][0] == "棉麻衬衫"
