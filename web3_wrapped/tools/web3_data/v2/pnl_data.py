import json
import logging
import os
from collections import defaultdict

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


# Function to get both coin ID and current price for a given token name
async def get_token_price_in_usd(token_name):
    # Try database first for coin ID
    if await coin_db.initialize():
        coin_id = await coin_db.get_coin_id(token_name)
        if coin_id:
            logger.debug(f"Found coin ID in database for {token_name}: {coin_id}")
        else:
            # Fallback to file for coin ID
            try:
                logger.debug(f"Falling back to file lookup for {token_name}")
                with open(coin_dict_file, "r") as f:
                    coin_dict = json.load(f)
                coin_id = coin_dict.get(token_name)
            except FileNotFoundError:
                logger.error(f"Error: {coin_dict_file} not found")
                return None

    if not coin_id:
        logger.warning(f"Coin name '{token_name}' not found in CoinGecko dictionary")
        return None

    # Get the coin data (categories and current price)
    headers = {"X-CG-PRO-API-KEY": API_KEY}
    response = requests.get(API_URL.format(coin_id), headers=headers)

    if response.status_code == 200:
        data = response.json()
        # Extract current price in USD
        price_usd = data["market_data"]["current_price"]["usd"]
        logger.debug(f"Retrieved price for {token_name}: ${price_usd}")
        return price_usd
    else:
        logger.warning(f"Failed to fetch data for {token_name}. Status code: {response.status_code}")
        return None


def calculate_pnl(swaps_data):
    """Calculate profit and loss metrics from swap transaction data.

    Args:
        swaps_data (dict): Dictionary containing swap transaction data with structure:
            {
                "swaps": [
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
            }

    Returns:
        dict: Dictionary containing PnL metrics:
            {
                "total_pnl": float,        # Total profit/loss across all trades
                "token_pnls": dict,        # PnL broken down by token
                "pairwise_pnls": dict,     # PnL broken down by trading pair
                "best_trade": dict,        # Details of most profitable trade
                "worst_trade": dict,       # Details of least profitable trade
                "best_trade_pnl": float,   # PnL of best trade
                "worst_trade_pnl": float,  # PnL of worst trade
                "error": str               # Error message if calculation fails
            }

    Raises:
        KeyError: If required fields are missing from swap data
        ValueError: If swap amounts are invalid
    """
    try:
        # Validate input data
        if not swaps_data or "swaps" not in swaps_data or not swaps_data["swaps"]:
            logger.warning("Invalid or empty swaps data received")
            return {
                "error": "Invalid or empty swaps data",
                "total_pnl": 0,
                "token_pnls": {},
                "pairwise_pnls": {},
                "best_trade": None,
                "worst_trade": None,
                "best_trade_pnl": None,
                "worst_trade_pnl": None,
            }

        logger.info(f"Starting PnL calculation for {len(swaps_data['swaps'])} swaps")

        # 1. Find all unique pairLabels
        pair_labels = set(swap.get("pairLabel") for swap in swaps_data["swaps"] if swap.get("pairLabel"))
        if not pair_labels:
            logger.warning("No valid pair labels found in swaps data")
            return {
                "error": "No valid pair labels found",
                "total_pnl": 0,
                "token_pnls": {},
                "pairwise_pnls": {},
                "best_trade": None,
                "worst_trade": None,
                "best_trade_pnl": None,
                "worst_trade_pnl": None,
            }

        logger.debug(f"Found {len(pair_labels)} unique trading pairs")

        # 2. Process each unique pairLabel
        total_pnl = 0
        token_pnls = defaultdict(float)
        pairwise_pnls = defaultdict(float)
        errors = []

        for pair_label in pair_labels:
            try:
                logger.debug(f"Processing pair: {pair_label}")
                net_bought = defaultdict(float)
                net_sold = defaultdict(float)

                # 3. Process transactions for the current pairLabel
                for swap in swaps_data["swaps"]:
                    try:
                        if swap.get("pairLabel") != pair_label:
                            continue

                        base_token = swap.get("baseToken")
                        quote_token = swap.get("quoteToken")

                        if not all([base_token, quote_token, swap.get("bought"), swap.get("sold")]):
                            logger.warning(f"Missing required fields in swap for pair {pair_label}")
                            errors.append(f"Missing required fields in swap for pair {pair_label}")
                            continue

                        # Safely extract token names
                        bought_data = swap.get("bought", {})
                        sold_data = swap.get("sold", {})

                        base_token_name = (
                            bought_data.get("name")
                            if base_token == bought_data.get("address")
                            else sold_data.get("name")
                        )
                        quote_token_name = (
                            bought_data.get("name")
                            if quote_token == bought_data.get("address")
                            else sold_data.get("name")
                        )

                        if not all([base_token_name, quote_token_name]):
                            logger.warning(f"Could not determine token names for pair {pair_label}")
                            errors.append(f"Could not determine token names for pair {pair_label}")
                            continue

                        # Safely convert amounts to float
                        try:
                            bought_amount = float(bought_data.get("amount", 0))
                            sold_amount = float(sold_data.get("amount", 0))
                        except (ValueError, TypeError):
                            logger.warning(f"Invalid amount format in swap for pair {pair_label}")
                            errors.append(f"Invalid amount format in swap for pair {pair_label}")
                            continue

                        if swap.get("transactionType") == "buy":
                            net_bought[base_token_name] += bought_amount
                            net_sold[quote_token_name] += sold_amount
                        elif swap.get("transactionType") == "sell":
                            net_bought[quote_token_name] += bought_amount
                            net_sold[base_token_name] += sold_amount

                    except Exception as e:
                        logger.error(f"Error processing swap in pair {pair_label}: {str(e)}")
                        errors.append(f"Error processing swap in pair {pair_label}: {str(e)}")
                        continue

                # 4. Calculate the net balance of each token
                net_balance = {}
                for token in net_bought | net_sold:
                    net_balance[token] = net_bought[token] - net_sold[token]

                # 5. Calculate the total USD value of the net balances
                net_balance_usd_value = {}
                for token, balance in net_balance.items():
                    token_price_usd = get_token_price_in_usd(token)
                    if token_price_usd is None:
                        logger.warning(f"Could not fetch price for token: {token}")
                        errors.append(f"Could not fetch price for token: {token}")
                        continue
                    try:
                        net_balance_usd_value[token] = balance * float(token_price_usd)
                        token_pnls[token] += net_balance_usd_value[token]
                        logger.debug(f"Calculated PnL for {token}: ${net_balance_usd_value[token]:.2f}")
                    except (ValueError, TypeError):
                        logger.warning(f"Invalid price format for token: {token}")
                        errors.append(f"Invalid price format for token: {token}")
                        continue

                # 6. Calculate the pairwise PnL
                if net_balance_usd_value:
                    pairwise_pnls[pair_label] = sum(net_balance_usd_value.values())
                    logger.debug(f"Calculated PnL for pair {pair_label}: ${pairwise_pnls[pair_label]:.2f}")

            except Exception as e:
                logger.error(f"Error processing pair {pair_label}: {str(e)}")
                errors.append(f"Error processing pair {pair_label}: {str(e)}")
                continue

        # 7. Calculate final results
        total_pnl = sum(pairwise_pnls.values())
        logger.info(f"Total PnL calculated: ${total_pnl:.2f}")

        # 8. Find the highest and lowest pairwise PnLs
        best_trade = max(pairwise_pnls, key=pairwise_pnls.get, default=None) if pairwise_pnls else None
        worst_trade = min(pairwise_pnls, key=pairwise_pnls.get, default=None) if pairwise_pnls else None

        if best_trade:
            logger.info(f"Best trade: {best_trade} (${pairwise_pnls[best_trade]:.2f})")
        if worst_trade:
            logger.info(f"Worst trade: {worst_trade} (${pairwise_pnls[worst_trade]:.2f})")

        return {
            "total_pnl": total_pnl,
            "token_pnls": dict(token_pnls),
            "pairwise_pnls": dict(pairwise_pnls),
            "best_trade": best_trade,
            "worst_trade": worst_trade,
            "best_trade_pnl": pairwise_pnls.get(best_trade, None),
            "worst_trade_pnl": pairwise_pnls.get(worst_trade, None),
            "errors": errors if errors else None,
        }

    except Exception as e:
        logger.error(f"Fatal error in calculate_pnl: {str(e)}")
        return {
            "error": f"Fatal error in calculate_pnl: {str(e)}",
            "total_pnl": 0,
            "token_pnls": {},
            "pairwise_pnls": {},
            "best_trade": None,
            "worst_trade": None,
            "best_trade_pnl": None,
            "worst_trade_pnl": None,
        }
