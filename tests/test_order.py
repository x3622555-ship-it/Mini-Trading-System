import pytest
from order import Order, OrderState

def test_initial_state_is_new():
    o = Order("AAPL", 100, "BUY")
    assert o.state == OrderState.NEW

def test_valid_transition_new_to_acked():
    o = Order("AAPL", 100, "BUY")
    o.transition(OrderState.ACKED)
    assert o.state == OrderState.ACKED

def test_invalid_transition_new_to_filled():
    o = Order("AAPL", 100, "BUY")
    o.transition(OrderState.FILLED)
    assert o.state == OrderState.NEW

def test_to_dict_output():
    o = Order("AAPL", 100, "BUY")
    d = o.to_dict()
    assert d["symbol"] == "AAPL"
    assert d["qty"] == 100
    assert d["side"] == "BUY"
    assert d["state"] == "NEW"
