import json
import os

import requests

# Define API Key and URL
API_URL = "https://pro-api.coingecko.com/api/v3/coins/{}"
API_KEY = os.getenv("COINGECKO_API_KEY")  # Ensure your API key is set in environment variables

# Get the directory where this script is located
coin_dict_file = "web3_wrapped/tools/web3_data/coin_dict.json"


# Function to read the coin dictionary and get the id by name
def get_coin_id_by_name(coin_name):
    try:
        # Load the coin dictionary from JSON file
        with open(coin_dict_file, "r") as f:
            coin_dict = json.load(f)
    except FileNotFoundError:
        print(f"Error: {coin_dict_file} not found. Please ensure the dictionary file exists.")
        return None

    # Lookup the coin ID in O(1) time using the dictionary
    return coin_dict.get(coin_name)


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
        return None, None


def get_token_details(token_name):
    """Get token details including categories and current price from CoinGecko.

    Args:
        token_name (str): Name of the token to look up

    Returns:
        dict: Token details with categories and price from CoinGecko, or
        str: Error message if token not found or API call fails

    Example return:
        {
            "token_name": "ethereum",
            "categories": ["Layer 1", "Smart Contract Platform"],  # Raw categories from CoinGecko
            "current_price_usd": 2000.00
        }
    """
    if not token_name:
        return "Error: token_name cannot be empty"

    coin_id = get_coin_id_by_name(token_name)
    if not coin_id:
        return f"Error: Coin with name {token_name} not found in dictionary"

    categories, price_usd = get_coin_data(coin_id)
    if categories is None:
        return f"Error: Failed to fetch data for {token_name}"

    return {
        "token_name": token_name,
        "categories": categories,  # Raw categories from CoinGecko API
        "current_price_usd": price_usd,
    }
