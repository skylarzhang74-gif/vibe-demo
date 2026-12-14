import pytest
from price import break_even

@pytest.mark.parametrize("cost,shipping,commission_rate,return_rate,loss,expected_price",
                         [(30,5,0.05,0.15,0,43.75),
                        (30, 5, 0.05, 0.15, 8, 45.25),
                        (100, 0, 0, 0, 5, 100.0),])
def test_break_even(cost,shipping,commission_rate,return_rate,loss,expected_price):
    assert round(break_even(cost,shipping,commission_rate,return_rate,loss),2) == expected_price

def test_impossible():
    with pytest.raises(ValueError):
        break_even(30, 5, 0.6, 0.5, 8)