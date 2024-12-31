import logging
import os
from datetime import datetime

import requests

from .pnl_data import calculate_pnl
from .wallet_category import get_tokens_categories

# Configure logging
log_level = os.getenv("LOG_LEVEL", "INFO")
logging.basicConfig(
    level=getattr(logging, log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

MORALIS_API_KEY = os.getenv("MORALIS_API_KEY")

EVM_BASE_URL = "https://deep-index.moralis.io/api/v2.2/wallets"
HEADERS = {"Accept": "application/json", "X-API-Key": MORALIS_API_KEY}


def fetch_history(wallet_address):
    url = f"{EVM_BASE_URL}/{wallet_address}/history?from_date=1704067200&chain=base&order=DESC"
    history = []
    cursor = None

    logger.info(f"Fetching transaction history for wallet: {wallet_address}")

    while True:
        try:
            current_url = f"{url}&cursor={cursor}" if cursor else url
            logger.debug(f"Fetching history with URL: {current_url}")

            response = requests.get(current_url, headers=HEADERS)
            response.raise_for_status()
            data = response.json()

            new_history = data.get("result", [])
            history.extend(new_history)
            logger.debug(f"Added {len(new_history)} transactions to history")

            cursor = data.get("cursor")
            if not cursor:
                logger.debug("No more pages to fetch")
                break

        except Exception as e:
            logger.error(f"Failed to fetch history for {wallet_address}: {str(e)}")
            break

    logger.info(f"Completed fetching history. Total transactions found: {len(history)}")
    return history


def fetch_swaps_evm(wallet_address):
    """Fetch swap transaction data for an EVM wallet address.

    Args:
        wallet_address (str): The EVM wallet address to fetch swaps for

    Returns:
        list: List of swap transactions with structure:
            [
                {
                    "pairLabel": str,  # Trading pair label (e.g. "ETH/USDC")
                    "baseToken": str,  # Base token symbol
                    "quoteToken": str, # Quote token symbol
                    "bought": {
                        "name": str,   # Token name
                        "amount": float # Amount bought
                    },
                    "sold": {
                        "name": str,   # Token name
                        "amount": float # Amount sold
                    }
                },
                ...
            ]

    Raises:
        requests.exceptions.RequestException: If API request fails
    """
    url = f"{EVM_BASE_URL}/{wallet_address}/swaps?chain=base&fromDate=1704067200&order=DESC"
    swaps = []
    cursor = None

    logger.info(f"Fetching EVM swaps for wallet: {wallet_address}")

    while True:
        try:
            current_url = f"{url}&cursor={cursor}" if cursor else url
            logger.debug(f"Fetching swaps with URL: {current_url}")

            response = requests.get(current_url, headers=HEADERS)
            response.raise_for_status()
            data = response.json()

            logger.debug(f"Received swap data: {data}")
            new_swaps = data.get("result", [])
            swaps.extend(new_swaps)
            logger.debug(f"Added {len(new_swaps)} swaps to the list")

            cursor = data.get("cursor")
            if not cursor:
                logger.debug("No more pages to fetch")
                break

        except Exception as e:
            logger.error(f"Failed to fetch swaps for {wallet_address}: {str(e)}")
            break

    logger.info(f"Completed fetching swaps. Total swaps found: {len(swaps)}")
    return swaps


def fetch_evm_wallet_data(wallet_address):
    logger.info(f"Starting EVM wallet data fetch for: {wallet_address}")

    swaps_data = fetch_swaps_evm(wallet_address)
    logger.debug(f"Fetched {len(swaps_data)} swaps")

    # pnl_data = calculate_pnl({"swaps": swaps_data})
    # logger.debug("Calculated PnL data")

    token_categories = get_tokens_categories(swaps_data)
    logger.debug(f"Fetched categories for {len(token_categories)} tokens")

    data = {
        "swaps": swaps_data,
        # "pnl": pnl_data,
        "token_categories": token_categories,
        "timestamp": str(datetime.utcnow().isoformat()),
    }

    logger.info(f"Completed wallet data fetch for: {wallet_address}")
    logger.debug(f"Final data: {data}")
    return data
