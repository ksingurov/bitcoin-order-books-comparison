# https://github.com/binance/binance-spot-api-docs/blob/master/rest-api.md#order-book

import requests
import json
from typing import Any


def get_binance_order_book(
        symbol: str,
        limit: int = 10,
        base_endpoint: str = "https://api.binance.com",
        api_endpoints: str = "/api/v3/depth"
        ) -> dict[str, Any]:
    params = {"symbol": symbol, "limit": limit}
    response = requests.get(base_endpoint + api_endpoints, params)
    return response.json()


def get_ask_side_binance(order_book):
    return order_book["asks"]


if __name__ == "__main__":
    symbol = "BTCUSDT"
    order_book = get_binance_order_book(symbol)
    ask_side = get_ask_side_binance(order_book)
    # print(json.dumps(order_book, indent=2))
    with open(f"order-book-binance-{symbol}.json", 'w') as f:
        json.dump(order_book, f, indent= 2)
    with open(f"ask-side-binance-{symbol}.json", 'w') as f:
        json.dump(ask_side, f, indent= 2)
