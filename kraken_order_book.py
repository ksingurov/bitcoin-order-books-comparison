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


def get_ask_side_kraken(
        pair: str,
        count: int = 10,
        base_endpoint: str = "https://api.kraken.com",
        api_endpoints: str = "/0/public/Depth"
        ) -> list[list[str]]:
    """Fetch the Kraken order book and return the ask side only."""

    def extract_ask_side(order_book: dict[str, Any], pair: str) -> list[list[str]]:
        ask_side = order_book["result"][pair]["asks"]
        return [ask_item[:2] for ask_item in ask_side]

    order_book = get_kraken_order_book(
        pair=pair,
        count=count,
        base_endpoint=base_endpoint,
        api_endpoints=api_endpoints
    )
    return extract_ask_side(order_book, pair)


if __name__ == "__main__":
    pair = "XXBTZUSD"

    order_book = get_kraken_order_book(pair)
    # print(json.dumps(order_book, indent=2))
    with open(f"order-book-kraken-{pair}.json", 'w') as f:
        json.dump(order_book, f, indent=2)

    ask_side = get_ask_side_kraken(pair)
    with open(f"ask-side-kraken-{pair}.json", 'w') as f:
        json.dump(ask_side, f, indent=2)
