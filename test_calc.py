import pytest
from calc import add,sub,div

@pytest.mark.parametrize("a,b,expected",[
	(1,2,3),
    (10, 20, 30),
    (0, 0, 0),
    (-1, 1, 0),

])

def test_add(a,b,expected):
    assert add(a, b) == expected

def test_sub():
	assert sub(10,4)==6
	assert sub(3,3)==0

def test_div():
	assert div(10,4)==2.5

def test_div_by_zero():
	with pytest.raises(ZeroDivisionError):
		div(1,0)