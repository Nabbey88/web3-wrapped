import logging
import os
from datetime import datetime, timezone

import requests
from dotenv import load_dotenv

from web3_wrapped.tools.utils import identify_address_type

# Load environment variables
load_dotenv()

# Configure logging
log_level = os.getenv("LOG_LEVEL", "INFO")
logging.basicConfig(level=getattr(logging, log_level), format="%(asctime)s - %(name)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

# Constants
MORALIS_BASE_URL = os.getenv("MORALIS_BASE_URL")
MORALIS_API_KEY = os.getenv("MORALIS_API_KEY")

if not MORALIS_API_KEY:
    raise ValueError("MORALIS_API_KEY not found in environment variables")


def get_wallet_token_swaps_evm(wallet_address: str) -> dict:
    """
    Fetch swap transactions for a wallet on Base chain within 2024.

    Args:
        wallet_address (str): The wallet address to query
        api_key (str): Moralis API key, defaults to environment variable

    Returns:
        dict: JSON response from Moralis API

    Raises:
        ValueError: If wallet address is invalid
        Exception: If API request fails
    """
    if identify_address_type(wallet_address) != "EVM":
        logger.error(f"Invalid EVM wallet address provided: {wallet_address}")
        raise ValueError("Only EVM wallet addresses are supported")

    if not wallet_address or not wallet_address.startswith("0x"):
        logger.error(f"Invalid wallet address provided: {wallet_address}")
        raise ValueError("Invalid wallet address")

    try:
        # Set start date to Jan 1, 2024 00:00:00 UTC
        start_date = datetime(2024, 1, 1, tzinfo=timezone.utc)
        from_date = start_date.isoformat()

        # Set end date to either today or Dec 31, 2024
        current_date = datetime.now(timezone.utc)
        end_of_2024 = datetime(2024, 12, 31, 23, 59, 59, tzinfo=timezone.utc)
        end_date = min(current_date, end_of_2024)
        to_date = end_date.isoformat()

        logger.debug(f"Date range: {from_date} to {to_date}")

        logger.info(f"Fetching swaps for wallet {wallet_address} from {from_date} to {to_date}")

        url = f"{MORALIS_BASE_URL}/wallets/{wallet_address}/swaps"

        headers = {"accept": "application/json", "X-API-Key": MORALIS_API_KEY}

        params = {"chain": "base", "fromDate": from_date, "toDate": to_date, "order": "DESC"}

        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()  # Raise an exception for bad status codes

        data = response.json()
        logger.info(f"Successfully fetched {len(data.get('result', []))} swaps")
        return data.get("result", [])

    except requests.exceptions.RequestException as e:
        logger.error(f"API request failed: {str(e)}")
        if hasattr(e.response, "text"):
            logger.error(f"Response text: {e.response.text}")
        raise Exception(f"Failed to fetch swaps data: {str(e)}")
    except Exception as e:
        logger.error(f"Unexpected error while fetching swaps: {str(e)}")
        raise


def get_wallet_transaction_history_evm(wallet_address: str) -> dict:
    """
    Fetch transaction history for a wallet on Base chain within 2024.

    Args:
        wallet_address (str): The wallet address to query
        api_key (str): Moralis API key, defaults to environment variable

    Returns:
        dict: JSON response from Moralis API containing transaction history

    Raises:
        ValueError: If wallet address is invalid
        Exception: If API request fails
    """
    if identify_address_type(wallet_address) != "EVM":
        logger.error(f"Invalid EVM wallet address provided: {wallet_address}")
        raise ValueError("Only EVM wallet addresses are supported")

    if not wallet_address or not wallet_address.startswith("0x"):
        logger.error(f"Invalid wallet address provided: {wallet_address}")
        raise ValueError("Invalid wallet address")

    try:
        # Set start date to Jan 1, 2024 00:00:00 UTC
        start_date = datetime(2024, 1, 1, tzinfo=timezone.utc)
        from_date = start_date.isoformat()

        # Set end date to either today or Dec 31, 2024
        current_date = datetime.now(timezone.utc)
        end_of_2024 = datetime(2024, 12, 31, 23, 59, 59, tzinfo=timezone.utc)
        end_date = min(current_date, end_of_2024)
        to_date = end_date.isoformat()

        logger.debug(f"Date range: {from_date} to {to_date}")

        url = f"{MORALIS_BASE_URL}/wallets/{wallet_address}/history"

        headers = {"accept": "application/json", "X-API-Key": MORALIS_API_KEY}

        params = {"chain": "base", "from_date": from_date, "to_date": to_date, "order": "DESC"}

        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()

        data = response.json()
        logger.info(f"Successfully fetched {len(data.get('result', []))} transactions")
        return data

    except requests.exceptions.RequestException as e:
        logger.error(f"API request failed: {str(e)}")
        if hasattr(e.response, "text"):
            logger.error(f"Response text: {e.response.text}")
        raise Exception(f"Failed to fetch transaction history: {str(e)}")
    except Exception as e:
        logger.error(f"Unexpected error while fetching transaction history: {str(e)}")
        raise


def get_wallet_profitability_evm(wallet_address: str) -> dict:
    """
    Fetch profitability metrics for a wallet on Base chain.

    Args:
        wallet_address (str): The wallet address to query

    Returns:
        dict: JSON response from Moralis API containing:
            - total_profit_loss
            - total_profit_loss_usd
            - best_trade
            - worst_trade
            - profitable_trades_count
            - unprofitable_trades_count

    Raises:
        ValueError: If wallet address is invalid
        Exception: If API request fails
    """
    if identify_address_type(wallet_address) != "EVM":
        logger.error(f"Invalid EVM wallet address provided: {wallet_address}")
        raise ValueError("Only EVM wallet addresses are supported")

    if not wallet_address or not wallet_address.startswith("0x"):
        logger.error(f"Invalid wallet address provided: {wallet_address}")
        raise ValueError("Invalid wallet address")

    try:
        url = f"{MORALIS_BASE_URL}/wallets/{wallet_address}/profitability"

        headers = {"accept": "application/json", "X-API-Key": MORALIS_API_KEY}

        days = 90
        params = {"chain": "base", "days": days}

        logger.info(f"Fetching profitability for wallet {wallet_address} over {days} days")
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()

        data = response.json()
        logger.info("Successfully fetched profitability data")
        logger.debug(f"PnL data: {data}")
        return data

    except requests.exceptions.RequestException as e:
        logger.error(f"API request failed: {str(e)}")
        if hasattr(e.response, "text"):
            logger.error(f"Response text: {e.response.text}")
        raise Exception(f"Failed to fetch profitability data: {str(e)}")
    except Exception as e:
        logger.error(f"Unexpected error while fetching profitability: {str(e)}")
        raise
