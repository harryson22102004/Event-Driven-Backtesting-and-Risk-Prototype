# Event-Driven Backtest and Risk Controls (Python)

A minimal, deterministic event-replay prototype that maintains top-of-book quotes, evaluates a toy signal, simulates fills, and enforces per-order and gross-position limits.

## Run
```sh
python3 backtest.py
```

## Included
- Timestamp-ordered event replay.
- Bid/ask state and midpoint calculation.
- Toy signal solely to exercise position and accounting paths.
- Maximum order quantity and maximum absolute position checks.
- Cash, position, marked equity and realized P&L fields.

## Limitations
Input is synthetic, the strategy is intentionally simplistic, fees/slippage/market impact are not modeled, and accounting should be independently validated before extension. This is not a live trading system, investment strategy or performance claim. Next steps: ingest documented market data, implement a fill model, transaction costs, daily loss limits, order throttles, deterministic seeded simulation and report generation.
