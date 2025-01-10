import logging
import os
from datetime import datetime, timedelta
import requests

from web3_wrapped.tools.web3_data.v3.evm_wallet_analysis import EVMTokenTradeAnalyzer
from web3_wrapped.tools.web3_data.v3.token_category import TokenCategory
from .category_store import InMemoryTokenCategoryStore, TokenCategoryStoreImpl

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

# db_url = os.environ.get("SWARMZERO_DATABASE_URL")
# if db_url:
#     token_category_store = TokenCategoryStoreImpl(db_url)
# else:
token_category_store = InMemoryTokenCategoryStore()

token_category_client = TokenCategory(token_category_store)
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
    # Calculate timestamps for 6 months ago from now
    now = datetime.now()
    six_months_ago = now - timedelta(days=180)
    from_timestamp = int(six_months_ago.timestamp())

    url = f"{EVM_BASE_URL}/{wallet_address}/swaps?chain=base&fromDate={from_timestamp}&order=DESC"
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


async def fetch_evm_wallet_data(wallet_address):
    logger.info(f"Starting EVM wallet data fetch for: {wallet_address}")
    await token_category_store.initialize()
    analyzer = EVMTokenTradeAnalyzer(wallet_address, token_category_client)
    wallet_analysis = await analyzer.analyze_trades_async();

    # Create summary data with both PnL and summarized swaps
    summary_data = {
        "wallet_analysis": wallet_analysis
    }

    logger.info(f"Completed wallet data fetch for: {wallet_address}")
    return summary_data
