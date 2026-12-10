from wc import count_lines

def test_count_lines():
	assert count_lines("a\nb\nc")==3

def test_empty():
	assert count_lines("")==0