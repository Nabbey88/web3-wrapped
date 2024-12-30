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
MORALIS_SOLANA_URL = os.getenv("MORALIS_SOLANA_URL")
MORALIS_API_KEY = os.getenv("MORALIS_API_KEY")
SOLANA_TRACKER_API_KEY = os.getenv("SOLANA_TRACKER_API_KEY")
SOLANA_TRACKER_API_URL = os.getenv("SOLANA_TRACKER_API_URL")

if not MORALIS_API_KEY:
    raise ValueError("MORALIS_API_KEY not found in environment variables")
if not SOLANA_TRACKER_API_KEY:
    raise ValueError("SOLANA_TRACKER_API_KEY not found in environment variables")
if not SOLANA_TRACKER_API_URL:
    raise ValueError("SOLANA_TRACKER_API_URL not found in environment variables")


def get_wallet_token_swaps_solana(wallet_address: str) -> dict:
    """
    Fetch swap transactions for a Solana wallet within 2024.

    Args:
        wallet_address (str): The Solana wallet address to query

    Returns:
        dict: JSON response from Moralis API containing swap data

    Raises:
        ValueError: If wallet address is invalid
        Exception: If API request fails
    """
    if identify_address_type(wallet_address) != "Solana":
        logger.error(f"Invalid Solana wallet address provided: {wallet_address}")
        raise ValueError("Only Solana wallet addresses are supported")

    if not wallet_address:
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

        url = f"{MORALIS_SOLANA_URL}/account/mainnet/{wallet_address}/swaps"

        headers = {"accept": "application/json", "X-API-Key": MORALIS_API_KEY}

        params = {"fromDate": from_date, "toDate": to_date, "order": "DESC"}

        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()

        data = response.json()
        logger.info(f"Successfully fetched {len(data.get('result', []))} Solana swaps")
        return data.get("result", [])

    except requests.exceptions.RequestException as e:
        logger.error(f"API request failed: {str(e)}")
        if hasattr(e.response, "text"):
            logger.error(f"Response text: {e.response.text}")
        raise Exception(f"Failed to fetch Solana swaps data: {str(e)}")
    except Exception as e:
        logger.error(f"Unexpected error while fetching Solana swaps: {str(e)}")
        raise


def get_wallet_portfolio_solana(wallet_address: str) -> dict:
    """
    Fetch portfolio data for a Solana wallet.

    Args:
        wallet_address (str): The Solana wallet address to query

    Returns:
        dict: JSON response containing:
            - nativeBalance: {
                solana: str (SOL amount),
                lamports: str (lamports amount)
              }
            - tokens: [{
                associatedTokenAddress: str,
                mint: str,
                name: str,
                symbol: str,
                amount: str,
                amountRaw: str,
                decimals: int
              }]
            - nfts: [{
                associatedTokenAddress: str,
                mint: str,
                name: str,
                symbol: str
              }]

    Raises:
        ValueError: If wallet address is invalid
        Exception: If API request fails
    """
    if identify_address_type(wallet_address) != "Solana":
        logger.error(f"Invalid Solana wallet address provided: {wallet_address}")
        raise ValueError("Only Solana wallet addresses are supported")

    if not wallet_address:
        logger.error(f"Invalid wallet address provided: {wallet_address}")
        raise ValueError("Invalid wallet address")

    try:
        url = f"{MORALIS_SOLANA_URL}/account/mainnet/{wallet_address}/portfolio"

        headers = {"accept": "application/json", "X-API-Key": MORALIS_API_KEY}

        response = requests.get(url, headers=headers)
        response.raise_for_status()

        data = response.json()
        tokens = data.get("tokens", [])
        nfts = data.get("nfts", [])
        logger.info(
            f"Successfully fetched portfolio with {len(tokens)} tokens and {len(nfts)} NFTs for wallet {wallet_address}"
        )
        return data

    except requests.exceptions.RequestException as e:
        logger.error(f"API request failed: {str(e)}")
        if hasattr(e.response, "text"):
            logger.error(f"Response text: {e.response.text}")
        raise Exception(f"Failed to fetch Solana portfolio data: {str(e)}")
    except Exception as e:
        logger.error(f"Unexpected error while fetching Solana portfolio: {str(e)}")
        raise


def get_wallet_profitability_solana(wallet_address: str) -> dict:
    """
    Fetch PnL data for a Solana wallet over the last 90 days.

    Args:
        wallet_address (str): The Solana wallet address to query

    Returns:
        dict: JSON response from SolanaTracker API containing PnL data

    Raises:
        ValueError: If wallet address is invalid
        Exception: If API request fails
    """
    if identify_address_type(wallet_address) != "Solana":
        logger.error(f"Invalid Solana wallet address provided: {wallet_address}")
        raise ValueError("Only Solana wallet addresses are supported")

    if not wallet_address:
        logger.error("Invalid wallet address provided: empty")
        raise ValueError("Invalid wallet address")

    try:
        url = f"{SOLANA_TRACKER_API_URL}/pnl/{wallet_address}"

        headers = {"accept": "application/json", "x-api-key": SOLANA_TRACKER_API_KEY}

        params = {"showHistoricPnL": "90d", "hideDetails": "true"}

        logger.info(f"Fetching PnL data for Solana wallet {wallet_address}")
        response = requests.get(url, headers=headers, params=params)
        response.raise_for_status()

        data = response.json()
        logger.info("Successfully fetched Solana PnL data")
        logger.debug(f"PnL data: {data}")
        return data

    except requests.exceptions.RequestException as e:
        logger.error(f"API request failed: {str(e)}")
        if hasattr(e.response, "text"):
            logger.error(f"Response text: {e.response.text}")
        raise Exception(f"Failed to fetch Solana PnL data: {str(e)}")
    except Exception as e:
        logger.error(f"Unexpected error while fetching Solana PnL: {str(e)}")
        raise
