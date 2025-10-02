from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
import json
from itertools import accumulate


@dataclass
class AskItem:
    price: Decimal
    size: Decimal
    cumulative_size: Decimal = Decimal(0)
    size_to_buy: Decimal = Decimal(0)
    amount: Decimal = Decimal(0)


def get_quote(ask_side_items: list, bid_size: Decimal):
    ask_items = [AskItem(Decimal(price), Decimal(size)) for price, size in ask_side_items]

    cumulative_sizes = list(accumulate(item.size for item in ask_items))
    for item, cum_size in zip(ask_items, cumulative_sizes):
        item.cumulative_size = cum_size

    for i, item in enumerate(ask_items):
        if item.cumulative_size < bid_size: #type: ignore
            item.size_to_buy = item.size
        elif i == 0:
            item.size_to_buy = min(item.size, bid_size)
        elif ask_items[i-1].cumulative_size < bid_size <= item.cumulative_size: #type: ignore
            item.size_to_buy = bid_size - ask_items[i-1].cumulative_size #type: ignore
        else:
            item.size_to_buy = Decimal(0)
        item.amount = item.price * item.size_to_buy

    total_amount = sum([a.amount for a in ask_items], Decimal(0))
    total_amount = total_amount.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return total_amount


if __name__ == "__main__":
    with open("ask-side-coinbase-BTC-USD.json", 'r') as f:
        ask_side_items = json.load(f)
    bid_size = Decimal("0.2")  # Set bid size
    result = get_quote(ask_side_items, bid_size)
    print(result)