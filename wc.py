import sys

def count_lines(text):
	return len(text.splitlines())

def count_words(text):
	return len(text.split())

if __name__== "__main__":
	path=sys.argv[1]
	with open(path,encoding="utf-8") as f:
		text= f.read()
	print(count_lines(text))
