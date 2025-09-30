# https://docs.cdp.coinbase.com/api-reference/advanced-trade-api/rest-api/public/get-public-product-book

from coinbase import jwt_generator
import json
import requests
from typing import Any


def get_api_key_and_secret() -> tuple[str, str]:
    with open('.secrets/cdp_api_key.json', 'r') as f:
        api_key_json = json.load(f)
    return api_key_json['name'], api_key_json['privateKey']


def get_jwt_token(
        api_key: str,
        api_secret: str,
        request_method: str = "GET",
        request_path: str = "/api/v3/brokerage/accounts"
    ):
    jwt_uri = jwt_generator.format_jwt_uri(request_method, request_path)
    jwt_token = jwt_generator.build_rest_jwt(jwt_uri, api_key, api_secret)
    return jwt_token


def get_coinbase_order_book(
        jwt_token: str,
        product_id: str,
        limit: int = 10,
        base_endpoint: str = "https://api.coinbase.com",
        api_endpoints: str = "/api/v3/brokerage/market/product_book"
        ) -> dict[str, Any]:
    headers = {"Authorization": f"Bearer {jwt_token}"}
    params = {"product_id": product_id, "limit": limit}
    response = requests.get(
        url=base_endpoint + api_endpoints,
        params=params,
        headers=headers
    )
    return response.json()


def get_ask_side_coinbase(order_book):
    ask_side = order_book["pricebook"]["asks"]
    ask_side = [[ask_item['price'], ask_item['size']] for ask_item in ask_side]
    return ask_side


if __name__ == "__main__":
    product_id = 'BTC-USD'

    api_key, api_secret = get_api_key_and_secret()
    jwt_token = get_jwt_token(api_key=api_key, api_secret=api_secret)
    order_book = get_coinbase_order_book(
        jwt_token=jwt_token,
        product_id=product_id
    )
    # print(json.dumps(order_book, indent=2))
    with open(f"order-book-coinbase-{product_id}.json", 'w') as f:
        json.dump(order_book, f, indent= 2)

    ask_side = get_ask_side_coinbase(order_book)
    with open(f"ask-side-coinbase-{product_id}.json", 'w') as f:
        json.dump(ask_side, f, indent= 2)
    
