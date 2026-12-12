import sys

def count_lines(text):
	return len(text.splitlines())

def count_words(text):
	return len(text.split())

def count_chars(text):
	return len(text)

if __name__== "__main__":
	path=sys.argv[1]
	with open(path,encoding="utf-8") as f:
		text= f.read()
	print(f"行数：{count_lines(text)}")
	print(f"词数：{count_words(text)}")
	print(f"字符数：{count_chars(text)}")