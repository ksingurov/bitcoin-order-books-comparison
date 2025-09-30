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

# def get_asks_from_binance_order_book


if __name__ == "__main__":
    symbol = "BTCUSDT"
    order_book = get_binance_order_book(symbol)
    print(json.dumps(order_book, indent=2))
