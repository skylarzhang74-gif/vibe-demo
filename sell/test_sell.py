from sell import build_prompt,parse_ads,parse_ads_json

def test_prompt_contains_name():
    assert "棉麻衬衫" in build_prompt("棉麻衬衫", "棉麻", 89.0)

def test_parse_ads_json():
    assert parse_ads_json('["透气不闷", "复古百搭", "显白"]')==["透气不闷", "复古百搭", "显白"]

def test_parse():
    assert parse_ads("第一条\n第二条\n第三条\n多余")==["第一条", "第二条", "第三条"]