#!/usr/bin/env python3
"""Deterministic event-driven toy backtest over a small synthetic quote/trade stream.
Not investment advice and not a production execution simulator."""
from dataclasses import dataclass
from typing import Iterable

@dataclass(frozen=True)
class Event:
    timestamp: int
    kind: str
    price: float
    quantity: int

@dataclass
class Position:
    quantity: int = 0
    cash: float = 0.0
    realized_pnl: float = 0.0

class RiskBook:
    def __init__(self, max_abs_position: int, max_order_qty: int):
        self.max_abs_position = max_abs_position
        self.max_order_qty = max_order_qty
        self.position = Position()
        self.rejected = 0

    def trade(self, signed_qty: int, price: float) -> bool:
        if abs(signed_qty) > self.max_order_qty or abs(self.position.quantity + signed_qty) > self.max_abs_position:
            self.rejected += 1
            return False
        old = self.position.quantity
        self.position.cash -= signed_qty * price
        new = old + signed_qty
        if old and (old > 0) != (new > 0):
            closed = min(abs(old), abs(signed_qty))
            avg_cost = -self.position.cash / old if old else price
            self.position.realized_pnl += closed * (price - avg_cost) * (1 if old > 0 else -1)
        self.position.quantity = new
        return True

    def equity(self, mark: float) -> float:
        return self.position.cash + self.position.quantity * mark


def run(events: Iterable[Event], threshold: float = 0.10):
    bid = ask = None
    risk = RiskBook(max_abs_position=100, max_order_qty=20)
    fills = 0
    for event in sorted(events, key=lambda x: x.timestamp):
        if event.kind == "BID": bid = event.price
        elif event.kind == "ASK": ask = event.price
        elif event.kind == "TRADE" and bid is not None and ask is not None and ask >= bid:
            mid = (bid + ask) / 2
            if event.price < mid - threshold:
                fills += risk.trade(+min(event.quantity, 5), event.price)
            elif event.price > mid + threshold:
                fills += risk.trade(-min(event.quantity, 5), event.price)
    mark = (bid + ask) / 2 if bid is not None and ask is not None else 0.0
    return {"fills": fills, "position": risk.position.quantity, "equity": risk.equity(mark),
            "realized_pnl": risk.position.realized_pnl, "rejected": risk.rejected, "mark": mark}


def main():
    events = [Event(1,"BID",100.0,10), Event(2,"ASK",100.2,10), Event(3,"TRADE",99.8,5),
              Event(4,"TRADE",100.4,5), Event(5,"BID",100.1,10), Event(6,"ASK",100.3,10)]
    result = run(events)
    assert result["fills"] >= 1
    assert abs(result["position"]) <= 100
    print("PASS synthetic event backtest", result)

if __name__ == "__main__": main()
