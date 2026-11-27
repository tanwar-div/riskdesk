import numpy as np


def historical_var(pnl_scenarios: np.ndarray, level: float = 0.95) -> float:
    """VaR as a positive loss number from an array of scenario P&Ls."""
    return float(-np.percentile(pnl_scenarios, (1 - level) * 100))


def monte_carlo_var(
    exposures: np.ndarray, returns: np.ndarray, level: float = 0.95, n: int = 100_000, seed: int = 0
) -> float:
    """Simulate n correlated return scenarios from historical mean/cov (vectorized)."""
    rng = np.random.default_rng(seed)
    mu, cov = returns.mean(axis=0), np.cov(returns, rowvar=False)
    scenarios = rng.multivariate_normal(mu, cov, size=n)
    return historical_var(scenarios @ exposures, level)


def historical_var_from_returns(exposures: np.ndarray, returns: np.ndarray, level: float = 0.95) -> float:
    return historical_var(returns @ exposures, level)
