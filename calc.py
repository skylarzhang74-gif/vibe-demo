import sys

def add(a, b):
    return a + b

def sub(a,b):
	return a-b

def div(a,b):
	return a/b

if __name__ == "__main__":
	op=sys.argv[1]
	a=int(sys.argv[2])
	b=int(sys.argv[3])
	if op=="add":
		print(add(a,b))
	else:
		print(sub(a,b))