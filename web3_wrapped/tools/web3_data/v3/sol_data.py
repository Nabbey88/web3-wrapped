import logging
import os
from datetime import datetime, timedelta

import requests

from .token_category import TokenCategory
from .sol_wallet_analysis import SolanaTokenTradeAnalyzer
from .category_store import InMemoryTokenCategoryStore, TokenCategoryStoreImpl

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

# db_url = os.environ.get("SWARMZERO_DATABASE_URL")
# if db_url:
#     token_category_store = TokenCategoryStoreImpl(db_url)
# else:
token_category_store = InMemoryTokenCategoryStore()
token_category_client = TokenCategory(token_category_store)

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
    # Calculate timestamps for 6 months ago from now
    now = datetime.now()
    six_months_ago = now - timedelta(days=180)
    from_timestamp = int(six_months_ago.timestamp())

    url = f"{SOLANA_BASE_URL}/{wallet_address}/swaps?fromDate={from_timestamp}&order=DESC"
    swaps = []
    cursor = None

    logger.info(f"Fetching Solana swaps for wallet: {wallet_address}")

    while True:
        try:
            current_url = f"{url}&cursor={cursor}" if cursor else url
            logger.debug(f"Fetching swaps with URL: {current_url}")

            response = requests.get(current_url, headers=HEADERS)
            response.raise_for_status()
            data = response.json()

            logger.debug(f"Received swap data: {data}")
            swaps.extend(data.get("result", []))
            logger.debug(f"Added {len(data.get('result', []))} swaps to the list")

            cursor = data.get("cursor")
            if len(swaps) > 500:
                logger.info(f"Found {len(swaps)} swaps, breaking")
                break
            if not cursor:
                logger.debug("No more pages to fetch")
                break

        except Exception as e:
            logger.error(f"Failed to fetch swaps for {wallet_address}: {str(e)}")
            break

    logger.info(f"Completed fetching swaps. Total swaps found: {len(swaps)}")
    return swaps


async def fetch_solana_wallet_data(wallet_address):
    logger.info(f"Starting Solana wallet data fetch for: {wallet_address}")
    await token_category_store.initialize()
    analyzer = SolanaTokenTradeAnalyzer(wallet_address, token_category_client)
    wallet_analysis = await analyzer.analyze_trades_async();

    # Create summary data with both PnL and summarized swaps
    summary_data = {
        "wallet_analysis": wallet_analysis
    }

    logger.info(f"Completed wallet data fetch for: {wallet_address}")
    print(summary_data)
    return summary_data