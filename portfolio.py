from dataclasses import dataclass, field
from typing import Dict


@dataclass
class Portfolio:
    holdings: Dict[str, int] = field(default_factory=dict)

    def add_stock(self, symbol: str, quantity: int) -> None:
        symbol = symbol.upper()
        self.holdings[symbol] = self.holdings.get(symbol, 0) + quantity

    def total_investment(self, stock_prices: Dict[str, float]) -> float:
        total = 0.0
        for symbol, quantity in self.holdings.items():
            price = stock_prices.get(symbol, 0.0)
            total += price * quantity
        return total

    def detailed_rows(self, stock_prices: Dict[str, float]):
        rows = []
        for symbol, quantity in self.holdings.items():
            price = stock_prices.get(symbol, 0.0)
            value = price * quantity
            rows.append((symbol, quantity, price, value))
        return rows