import numpy as np

from riskdesk.portfolio import Portfolio
from riskdesk.var import historical_var


def test_mtm():
    pf = Portfolio()
    pf.trade("X", 2, 100, multiplier=10)
    assert pf.unrealized({"X": 101}) == 20


def test_var():
    assert historical_var(np.arange(-100, 100), 0.95) > 0
