from dataclasses import dataclass


@dataclass
class RiskConfig:
    max_contracts: float = 50
    target_daily_risk: float = 10_000   # currency risk per position
    stop_loss_pct: float = 0.05
    enabled: bool = True


class RiskEngine:
    def __init__(self, config: RiskConfig):
        self.cfg = config

    def size(self, price: float, daily_vol: float, multiplier: float = 1.0) -> float:
        """Contracts such that one-day 1-sigma move ~ target_daily_risk."""
        if not self.cfg.enabled:
            return self.cfg.max_contracts
        per_contract = price * daily_vol * multiplier
        n = self.cfg.target_daily_risk / per_contract if per_contract else 0
        return min(n, self.cfg.max_contracts)

    def within_limit(self, current_qty: float, add_qty: float) -> bool:
        return not self.cfg.enabled or abs(current_qty + add_qty) <= self.cfg.max_contracts

    def stop_hit(self, entry: float, price: float, side: int) -> bool:
        return self.cfg.enabled and (price / entry - 1) * side < -self.cfg.stop_loss_pct
