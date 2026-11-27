import numpy as np

from .portfolio import Portfolio
from .risk import RiskConfig, RiskEngine


def simulate(n_trades: int = 10_000, config: RiskConfig | None = None, seed: int = 0):
    """Random-walk futures prices with random entries; returns equity curve."""
    rng = np.random.default_rng(seed)
    engine = RiskEngine(config or RiskConfig())
    pf = Portfolio()
    price, vol, mult = 100.0, 0.01, 10.0
    entry, side, equity = None, 0, []
    for _ in range(n_trades):
        price *= 1 + rng.normal(0, vol)
        if side and engine.stop_hit(entry, price, side):
            pf.trade("FUT", -pf.positions["FUT"].qty, price)
            side = 0
        elif not side and rng.random() < 0.05:
            side = rng.choice([-1, 1])
            qty = side * engine.size(price, vol, mult)
            if engine.within_limit(0, qty):
                pf.trade("FUT", qty, price, multiplier=mult, margin=price * mult * 0.1)
                entry = price
            else:
                side = 0
        equity.append(pf.equity({"FUT": price}))
    return np.array(equity)
