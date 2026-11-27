from dataclasses import dataclass, field


@dataclass
class Position:
    qty: float = 0.0          # signed contracts
    avg_price: float = 0.0
    multiplier: float = 1.0
    margin_per_contract: float = 0.0


@dataclass
class Portfolio:
    cash: float = 1_000_000.0
    positions: dict = field(default_factory=dict)
    realized: float = 0.0
    trades: int = 0

    def trade(self, symbol: str, qty: float, price: float, multiplier=1.0, margin=0.0):
        p = self.positions.setdefault(symbol, Position(multiplier=multiplier, margin_per_contract=margin))
        if p.qty == 0 or (p.qty > 0) == (qty > 0):
            total = p.qty + qty
            p.avg_price = (p.avg_price * p.qty + price * qty) / total if total else 0.0
        else:
            closed = min(abs(qty), abs(p.qty)) * (1 if p.qty > 0 else -1)
            self.realized += closed * (price - p.avg_price) * p.multiplier
            if abs(qty) > abs(p.qty):
                p.avg_price = price
        p.qty += qty
        self.trades += 1

    def unrealized(self, prices: dict) -> float:
        return sum(p.qty * (prices[s] - p.avg_price) * p.multiplier for s, p in self.positions.items())

    def equity(self, prices: dict) -> float:
        return self.cash + self.realized + self.unrealized(prices)

    def margin_used(self) -> float:
        return sum(abs(p.qty) * p.margin_per_contract for p in self.positions.values())

    def margin_ok(self, prices: dict) -> bool:
        return self.equity(prices) >= self.margin_used()

    def exposure(self, prices: dict) -> dict:
        return {s: p.qty * prices[s] * p.multiplier for s, p in self.positions.items()}
