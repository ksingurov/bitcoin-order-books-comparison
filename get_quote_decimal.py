from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
import json
from collections.abc import Iterable

def get_quote(asks: Iterable[tuple[str, str]], bid_size: Decimal) -> Decimal:
    remaining = bid_size
    total = Decimal("0")
    for price_str, size_str in asks:
        if remaining <= 0:
            break
        price = Decimal(price_str)
        size = Decimal(size_str)
        fill = min(size, remaining)
        total += fill * price
        remaining -= fill
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


if __name__ == "__main__":
    with open("ask-side-coinbase-BTC-USD.json", 'r') as f:
        ask_side_items = json.load(f)
    bid_size = Decimal("0.2")  # Set bid size
    result = get_quote(ask_side_items, bid_size)
    print(result)