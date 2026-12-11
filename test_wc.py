from wc import count_lines,count_words

def test_count_lines():
	assert count_lines("a\nb\nc")==3

def test_empty():
	assert count_lines("")==0

def test_count_words():
	assert count_words("a b c")==3
	assert count_words("   a  b   ")==2