import pytest
from price import break_even

@pytest.mark.parametrize("cost,shipping,commission_rate,return_rate,expected_price",
                         [(30,5,0.05,0.15,43.75)])
def test_break_even(cost,shipping,commission_rate,return_rate,expected_price):
    assert round(break_even(cost,shipping,commission_rate,return_rate),2) == expected_price