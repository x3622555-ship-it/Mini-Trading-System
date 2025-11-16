import pytest
from fix_parser import FixParser

def test_parse_valid_fix():
    p = FixParser()
    msg = "8=FIX.4.2|35=D|55=AAPL|54=1|38=100|10=128"
    result = p.parse(msg)
    assert result["55"] == "AAPL"

def test_missing_required_tag():
    p = FixParser()
    msg = "8=FIX.4.2|35=D|54=1|38=100"
    with pytest.raises(ValueError):
        p.parse(msg)

def test_accepts_pipe_separator():
    p = FixParser()
    msg = "8=FIX.4.2|35=D|55=MSFT|54=2|38=200"
    result = p.parse(msg)
    assert result["55"] == "MSFT"

def test_accepts_soh_separator():
    p = FixParser()
    msg = "8=FIX.4.2\x0135=D\x0155=GOOG\x0154=1\x0138=150"
    result = p.parse(msg)
    assert result["55"] == "GOOG"
