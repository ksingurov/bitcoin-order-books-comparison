# https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/public/get-public-product-book

from coinbase import jwt_generator
import json
import requests
from typing import Any


def _get_api_key_and_secret(secret_path: str) -> tuple[str, str]:
    with open(secret_path, 'r') as f:
        api_key_json = json.load(f)
    return api_key_json['name'], api_key_json['privateKey']


def _get_jwt_token(
        api_key: str,
        api_secret: str,
        request_method: str = "GET",
        request_path: str = "/api/v3/brokerage/accounts"
    ) -> str:
    jwt_uri = jwt_generator.format_jwt_uri(request_method, request_path)
    jwt_token = jwt_generator.build_rest_jwt(jwt_uri, api_key, api_secret)
    return jwt_token


def get_coinbase_order_book(
        product_id: str,
        limit: int = 10,
        *,
        secret_path: str | None = None,
        api_key: str | None = None,
        api_secret: str | None = None,
        request_method: str = "GET",
        request_path: str | None = None,
        base_endpoint: str = "https://api.coinbase.com",
        api_endpoints: str = "/api/v3/brokerage/market/product_book"
        ) -> dict[str, Any]:
    if api_key is None or api_secret is None:
        if secret_path is None:
            raise ValueError("Provide api_key/api_secret or a secret_path to load them.")
        api_key, api_secret = _get_api_key_and_secret(secret_path)

    jwt_token = _get_jwt_token(
        api_key=api_key,
        api_secret=api_secret,
        request_method=request_method,
        request_path=request_path or api_endpoints
    )

    headers = {"Authorization": f"Bearer {jwt_token}"}
    params = {"product_id": product_id, "limit": limit}
    response = requests.get(
        url=base_endpoint + api_endpoints,
        params=params,
        headers=headers
    )
    return response.json()

def get_ask_side_coinbase(
        product_id: str,
        limit: int = 10,
        *,
        secret_path: str | None = None,
        api_key: str | None = None,
        api_secret: str | None = None,
        request_method: str = "GET",
        request_path: str | None = None,
        base_endpoint: str = "https://api.coinbase.com",
        api_endpoints: str = "/api/v3/brokerage/market/product_book"
        ) -> list[list[str]]:
    """Fetch the Coinbase order book and return the ask side only."""

    def extract_ask_side(order_book: dict[str, Any]) -> list[list[str]]:
        ask_side = order_book["pricebook"]["asks"]
        return [[ask_item['price'], ask_item['size']] for ask_item in ask_side]

    order_book = get_coinbase_order_book(
        product_id=product_id,
        limit=limit,
        secret_path=secret_path,
        api_key=api_key,
        api_secret=api_secret,
        request_method=request_method,
        request_path=request_path,
        base_endpoint=base_endpoint,
        api_endpoints=api_endpoints
    )
    return extract_ask_side(order_book)


if __name__ == "__main__":
    product_id = 'BTC-USD'

    order_book = get_coinbase_order_book(
        product_id=product_id,
        secret_path=".secrets/cdp_api_key.json"
    )
    with open(f"order-book-coinbase-{product_id}.json", 'w') as f:
        json.dump(order_book, f, indent=2)

    ask_side = get_ask_side_coinbase(
        product_id=product_id,
        secret_path=".secrets/cdp_api_key.json"
    )
    with open(f"ask-side-coinbase-{product_id}.json", 'w') as f:
        json.dump(ask_side, f, indent=2)
