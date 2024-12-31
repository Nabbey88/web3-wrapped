import logging
import os
from datetime import datetime

import requests

# from .pnl_data import calculate_pnl  # Keep for future use
from .wallet_category import get_tokens_categories

# Configure logging
log_level = os.getenv("LOG_LEVEL", "INFO")
logging.basicConfig(
    level=getattr(logging, log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

MORALIS_API_KEY = os.getenv("MORALIS_API_KEY")

SOLANA_BASE_URL = "https://solana-gateway.moralis.io/account/mainnet"
HEADERS = {"Accept": "application/json", "X-API-Key": MORALIS_API_KEY}


def fetch_native_balance(wallet_address):
    url = f"{SOLANA_BASE_URL}/{wallet_address}/balance"
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        data = response.json()
        logger.debug(f"Native balance for {wallet_address}: {data}")
        return {"lamports": data.get("lamports", 0), "solana": data.get("solana", 0)}
    except Exception as e:
        logger.error(f"Failed to fetch native balance for {wallet_address}: {str(e)}")
        return {}


def fetch_spl_token_balance(wallet_address):
    url = f"{SOLANA_BASE_URL}/{wallet_address}/tokens"
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        tokens = response.json()
        logger.debug(f"SPL tokens for {wallet_address}: {tokens}")
        return tokens
    except Exception as e:
        logger.error(f"Failed to fetch SPL token balance for {wallet_address}: {str(e)}")
        return []


def fetch_nfts(wallet_address):
    url = f"{SOLANA_BASE_URL}/{wallet_address}/nft"
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        nfts = response.json()
        logger.debug(f"NFTs for {wallet_address}: {nfts}")
        return nfts
    except Exception as e:
        logger.error(f"Failed to fetch NFTs for {wallet_address}: {str(e)}")
        return []


def fetch_portfolio(wallet_address):
    url = f"{SOLANA_BASE_URL}/{wallet_address}/portfolio"
    try:
        response = requests.get(url, headers=HEADERS)
        response.raise_for_status()
        data = response.json()
        logger.debug(f"Portfolio for {wallet_address}: {data}")
        return data.get("tokens", [])
    except Exception as e:
        logger.error(f"Failed to fetch portfolio for {wallet_address}: {str(e)}")
        return []


def fetch_swaps_solana(wallet_address):
    """Fetch swap transaction data for a Solana wallet address.

    Args:
        wallet_address (str): The Solana wallet address to fetch swaps for

    Returns:
        list: List of swap transactions with structure:
            [
                {
                    "pairLabel": str,  # Trading pair label (e.g. "SOL/USDC")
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
    url = f"{SOLANA_BASE_URL}/{wallet_address}/swaps?fromDate=1704067200&order=DESC"
    swaps = []
    cursor = None
    max_swaps = 100  # Limit to 100 most recent swaps

    logger.info(f"Fetching Solana swaps for wallet: {wallet_address}")

    while True and len(swaps) < max_swaps:
        try:
            current_url = f"{url}&cursor={cursor}" if cursor else url
            logger.debug(f"Fetching swaps with URL: {current_url}")

            response = requests.get(current_url, headers=HEADERS)
            response.raise_for_status()
            data = response.json()

            logger.debug(f"Received swap data: {data}")
            new_swaps = data.get("result", [])

            # Filter only essential fields
            filtered_swaps = []
            for swap in new_swaps:
                filtered_swap = {
                    "pairLabel": swap.get("pairLabel", ""),
                    "bought": {
                        "name": swap.get("bought", {}).get("name", ""),
                        "amount": swap.get("bought", {}).get("amount", 0),
                    },
                    "sold": {
                        "name": swap.get("sold", {}).get("name", ""),
                        "amount": swap.get("sold", {}).get("amount", 0),
                    },
                }
                filtered_swaps.append(filtered_swap)

            swaps.extend(filtered_swaps)
            logger.debug(f"Added {len(filtered_swaps)} swaps to the list")

            if len(swaps) >= max_swaps:
                logger.info(f"Reached max swaps limit of {max_swaps}")
                swaps = swaps[:max_swaps]
                break

            cursor = data.get("cursor")
            if not cursor:
                logger.debug("No more pages to fetch")
                break

        except Exception as e:
            logger.error(f"Failed to fetch swaps for {wallet_address}: {str(e)}")
            break

    logger.info(f"Completed fetching swaps. Total swaps found: {len(swaps)}")
    return swaps


def fetch_solana_wallet_data(wallet_address):
    logger.info(f"Starting Solana wallet data fetch for: {wallet_address}")

    swaps_data = fetch_swaps_solana(wallet_address)
    logger.debug(f"Fetched {len(swaps_data)} swaps")

    # Get categories for unique tokens only
    unique_tokens = set()
    for swap in swaps_data:
        unique_tokens.add(swap["bought"]["name"])
        unique_tokens.add(swap["sold"]["name"])

    # Create summary data
    summary_data = {
        "total_swaps": len(swaps_data),
        "unique_tokens": len(unique_tokens),
        "tokens_traded": list(unique_tokens),
        "recent_swaps": swaps_data[:10],  # Only include 10 most recent swaps
        "timestamp": str(datetime.utcnow().isoformat()),
    }

    # Get categories only for unique tokens
    token_categories = get_tokens_categories(swaps_data[:10])  # Only get categories for recent swaps
    summary_data["token_categories"] = token_categories

    # Keep original data structure commented for reference
    # data = {
    #     "swaps": swaps_data,
    #     "pnl": calculate_pnl({"swaps": swaps_data}),
    #     "token_categories": token_categories,
    #     "timestamp": str(datetime.utcnow().isoformat()),
    # }

    logger.info(f"Completed wallet data fetch for: {wallet_address}")
    logger.debug(f"Final data: {summary_data}")
    return summary_data
