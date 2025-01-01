import json
import logging
import os

import requests

from scripts.db import coin_db

# Configure logging
log_level = os.getenv("LOG_LEVEL", "INFO")
logging.basicConfig(
    level=getattr(logging, log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

# Define API Key and URL
API_URL = "https://pro-api.coingecko.com/api/v3/coins/{}"
API_KEY = os.getenv("COINGECKO_API_KEY")  # Ensure your API key is set in environment variables

coin_dict_file = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(__file__)))), "data", "coin_dict.json"
)


# Function to read the coin dictionary and get the id by name
async def get_coin_id_by_name(coin_name):
    # Try database first
    if await coin_db.initialize():
        coin_id = await coin_db.get_coin_id(coin_name)
        if coin_id:
            logger.debug(f"Found coin ID in database for {coin_name}: {coin_id}")
            return coin_id

    # Fallback to file
    try:
        logger.debug(f"Falling back to file lookup for {coin_name}")
        with open(coin_dict_file, "r") as f:
            coin_dict = json.load(f)
        return coin_dict.get(coin_name)
    except FileNotFoundError:
        logger.error(f"Error: {coin_dict_file} not found")
        return None


# Function to get categories and price from CoinGecko API
def get_coin_data(coin_id):
    headers = {"X-CG-PRO-API-KEY": API_KEY}

    # Make API call to fetch the coin data
    response = requests.get(API_URL.format(coin_id), headers=headers)
    if response.status_code == 200:
        data = response.json()
        # Extract categories and current price in USD
        categories = data.get("categories", [])
        current_price_usd = data["market_data"]["current_price"]["usd"]
        return categories, current_price_usd
    else:
        logger.warning(f"Failed to fetch data for coin ID {coin_id}. Status code: {response.status_code}")
        return None, None


def get_token_details(token_name):
    try:
        # Get coin ID
        coin_id = get_coin_id_by_name(token_name)
        if not coin_id:
            logger.warning(f"Coin with name {token_name} not found in the coingecko token id list.")
            return None

        # Get categories and price data
        categories, price_usd = get_coin_data(coin_id)
        if categories is None or price_usd is None:
            logger.warning(f"Failed to fetch data for {token_name} from coingecko api")
            return None

        # Return the token details
        return {"token_name": token_name, "categories": categories, "current_price_usd": price_usd}

    except Exception as e:
        logger.error(f"Unexpected error while processing {token_name}: {str(e)}")
        return None


async def get_tokens_categories(swaps_data):
    """
    Extract token categories from swap transaction data.

    Args:
        swaps_data (list): List of swap transactions with structure:
            [
                {
                    "bought": {
                        "name": str,   # Token name that was bought
                    },
                    "sold": {
                        "name": str,   # Token name that was sold
                    }
                },
                ...
            ]

    Returns:
        dict: Dictionary mapping token names to their categories:
            {
                "token_name": ["category1", "category2", ...],
                ...
            }
            Only includes tokens that have category data from CoinGecko.
            Tokens without categories are omitted.

    Note:
        - Processes each unique token only once using a set for efficiency
        - Makes API calls to CoinGecko to fetch token categories
        - Handles both bought and sold tokens from swap transactions
    """
    token_categories = {}
    processed_tokens = set()  # Keep track of tokens we've already processed

    logger.info(f"Processing categories for {len(swaps_data)} swap transactions")

    for swap in swaps_data:
        # Process bought token
        bought_token = swap.get("bought", {}).get("name")
        if bought_token and bought_token not in processed_tokens:
            processed_tokens.add(bought_token)  # Mark as processed
            token_details = await get_token_details(bought_token)
            if token_details and token_details.get("categories"):  # Only add if we got categories
                token_categories[bought_token] = token_details["categories"]
                logger.debug(f"Added categories for bought token: {bought_token}")

        # Process sold token
        sold_token = swap.get("sold", {}).get("name")
        if sold_token and sold_token not in processed_tokens:
            processed_tokens.add(sold_token)  # Mark as processed
            token_details = get_token_details(sold_token)
            if token_details and token_details.get("categories"):  # Only add if we got categories
                token_categories[sold_token] = token_details["categories"]
                logger.debug(f"Added categories for sold token: {sold_token}")

    logger.info(f"Completed processing. Found categories for {len(token_categories)} tokens")
    return token_categories
