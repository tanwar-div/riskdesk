# riskdesk

Barebones derivatives trading simulator with a risk engine.

- Futures position management, mark-to-market P&L, margin monitoring, exposure tracking
- 95% / 99% Value at Risk: historical simulation and Monte Carlo (vectorized NumPy)
- Configurable risk engine: position limits, volatility-based sizing, stop-loss

## Layout

```
riskdesk/
  portfolio.py  # positions, trades, MTM P&L, margin, exposure
  var.py        # historical and Monte Carlo VaR
  risk.py       # RiskConfig and RiskEngine (limits, sizing, stops)
  simulator.py  # random trade/price simulation loop
main.py         # example run
```

## Run

```bash
pip install -r requirements.txt
python main.py
```
