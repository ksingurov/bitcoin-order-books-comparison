# https://docs.kraken.com/api/docs/rest-api/get-order-book/

import requests
import json
from typing import Any


def get_kraken_order_book(
        pair: str,
        count: int = 10,
        base_endpoint: str = "https://api.kraken.com",
        api_endpoints: str = "/0/public/Depth"
        ) -> dict[str, Any]:
    params = {"pair": pair, "count": count}
    response = requests.get(base_endpoint + api_endpoints, params)
    return response.json()


def get_ask_side_kraken(order_book, pair):
    ask_side = order_book["result"][pair]["asks"]
    ask_side = [ask_item[:2] for ask_item in ask_side]
    return ask_side


if __name__ == "__main__":
    pair = "XXBTZUSD"

    order_book = get_kraken_order_book(pair)
    # print(json.dumps(order_book, indent=2))
    with open(f"order-book-kraken-{pair}.json", 'w') as f:
        json.dump(order_book, f, indent= 2)

    ask_side = get_ask_side_kraken(order_book, pair)
    with open(f"ask-side-kraken-{pair}.json", 'w') as f:
        json.dump(ask_side, f, indent= 2)
