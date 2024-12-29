import json
import logging
from typing import Optional

import requests
from pydantic import BaseModel

from moralis_client.evm.moralis_evm.api.nft_api import NFTApi
from moralis_client.evm.moralis_evm.api.wallets_api import WalletsApi
from moralis_client.evm.moralis_evm.api_client import ApiClient
from moralis_client.evm.moralis_evm.configuration import Configuration
from moralis_client.evm.moralis_evm.models.erc20_token_balance_with_price_result import Erc20TokenBalanceWithPriceResult
from moralis_client.evm.moralis_evm.models.get_swaps_by_wallet_address_response import GetSwapsByWalletAddressResponse
from moralis_client.evm.moralis_evm.models.wallet_history import WalletHistory
from moralis_client.evm.moralis_evm.models.wallet_profitability_response import WalletProfitabilityResponse

# Set up logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


class CustomTokenBalance(BaseModel):
    token_address: str
    name: str
    symbol: str
    logo: Optional[str]
    thumbnail: Optional[str]
    decimals: str
    balance: str
    usd_price: str
    usd_price_24hr_percent_change: str
    usd_price_24hr_usd_change: str
    usd_value_24hr_usd_change: str


class CustomWalletsApi(WalletsApi):
    def get_wallet_token_balances_price(self, address, chain="base"):
        """Get ERC20 token balances with prices by wallet"""
        # Concatenate host with the URL path
        url = f"{self.api_client.configuration.host}/wallets/{address}/tokens?chain={chain}"

        # Add API key to headers
        headers = {"x-api-key": self.api_client.configuration.api_key["ApiKeyAuth"]}

        response = self.api_client.call_api(
            method="GET", url=url, header_params=headers, _request_timeout=None  # Include headers with API key
        )

        # Get data from response using read() method
        response_data = json.loads(response.read())
        logger.debug(f"Raw response from API: {response_data}")

        # Check for error response
        if "message" in response_data:
            raise ValueError(f"API Error: {response_data['message']}")

        # Convert float values to strings and create custom model
        result = []
        for token in response_data["result"]:
            token_data = {
                "token_address": token["token_address"],
                "name": token["name"],
                "symbol": token["symbol"],
                "logo": token.get("logo"),
                "thumbnail": token.get("thumbnail"),
                "decimals": str(token["decimals"]),
                "balance": str(token["balance"]),
                "usd_price": str(token["usd_price"]),
                "usd_price_24hr_percent_change": str(token["usd_price_24hr_percent_change"]),
                "usd_price_24hr_usd_change": str(token["usd_price_24hr_usd_change"]),
                "usd_value_24hr_usd_change": str(token["usd_value_24hr_usd_change"]),
            }
            result.append(CustomTokenBalance(**token_data))

        return {"result": result}

    def get_wallet_history(self, address, chain="eth", from_date=None, to_date=None):
        """Get complete history of wallets"""
        # Concatenate host with the URL path
        url = f"{self.api_client.configuration.host}/wallets/{address}/history"

        # Add parameters
        params = {"chain": chain}
        if from_date:
            params["from_date"] = from_date
        if to_date:
            params["to_date"] = to_date

        # Add API key to headers
        headers = {"x-api-key": self.api_client.configuration.api_key["ApiKeyAuth"]}

        # Make raw request instead of using deserialization
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()

        return response.json()

    def get_swaps_by_wallet_address(self, address, chain="eth", from_date=None, to_date=None):
        """Get swaps by wallet address"""
        # Concatenate host with the URL path
        url = f"{self.api_client.configuration.host}/wallets/{address}/swaps"

        # Add parameters
        params = {"chain": chain}
        if from_date:
            params["from_date"] = from_date
        if to_date:
            params["to_date"] = to_date

        # Add API key to headers
        headers = {"x-api-key": self.api_client.configuration.api_key["ApiKeyAuth"]}

        # Make raw request instead of using deserialization
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()

        return response.json()


class MoralisClient:
    def __init__(self, api_key, host="https://deep-index.moralis.io/api/v2.2"):
        configuration = Configuration()
        configuration.api_key["ApiKeyAuth"] = api_key
        configuration.host = host  # Accept host as parameter
        self.api_client = ApiClient(configuration)
        self.wallets_api = CustomWalletsApi(self.api_client)
        self.nft_api = NFTApi(self.api_client)


# Re-export the models and classes we need
__all__ = [
    "MoralisClient",
    "Configuration",
    "ApiClient",
    "Erc20TokenBalanceWithPriceResult",
    "WalletHistory",
    "GetSwapsByWalletAddressResponse",
    "WalletProfitabilityResponse",
]
