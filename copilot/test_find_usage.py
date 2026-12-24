from find_usage import find_usage


# 因为 tmp_path 传进来时本身已经是一个 Path 对象，不是字符串；
def test_find_usage(tmp_path):
    (tmp_path / "a.py").write_text("def foo():   \n return a   ", encoding="utf-8")
    hits = find_usage("foo", tmp_path)
    assert len(hits) == 1
    assert "a.py" in hits[0]
