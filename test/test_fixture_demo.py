import pytest


@pytest.fixture
def sample_file(tmp_path):
    p = tmp_path / "sample.txt"
    p.write_text("""This is a sample file.""", encoding="utf-8")
    return p


def test_sample_file(sample_file):
    assert sample_file.read_text(encoding="utf-8") == "This is a sample file."
