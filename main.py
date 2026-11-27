import numpy as np

from riskdesk.risk import RiskConfig
from riskdesk.simulator import simulate
from riskdesk.var import historical_var, monte_carlo_var


def max_dd(eq):
    return float((eq / np.maximum.accumulate(eq) - 1).min())


def main():
    base = simulate(config=RiskConfig(enabled=False))
    managed = simulate(config=RiskConfig())
    print(f"max drawdown  baseline={max_dd(base):.1%}  managed={max_dd(managed):.1%}")

    rets = np.random.default_rng(1).normal(0, 0.01, size=(500, 3))
    exposure = np.array([1e6, 5e5, -3e5])
    for lvl in (0.95, 0.99):
        print(f"VaR {lvl:.0%}  hist={historical_var(rets @ exposure, lvl):,.0f}  "
              f"mc={monte_carlo_var(exposure, rets, lvl):,.0f}")


if __name__ == "__main__":
    main()
