import logging
import math
import os
from collections import Counter
from datetime import datetime
from typing import Dict, List

import requests
from dotenv import load_dotenv

from moralis_client import MoralisClient
from personas import PERSONAS

load_dotenv()
logger = logging.getLogger(__name__)


class WalletAnalyzerError(Exception):
    """Base exception for WalletAnalyzer"""

    pass


class APIError(WalletAnalyzerError):
    """Raised when API requests fail"""

    pass


class DataValidationError(WalletAnalyzerError):
    """Raised when data validation fails"""

    pass


class WalletAnalyzer:
    """Tool for analyzing crypto wallet behavior and determining personas."""

    def __init__(self):
        """Initialize wallet analyzer."""
        # Setup Moralis client
        api_key = os.getenv("MORALIS_API_KEY")
        if not api_key:
            raise ValueError("MORALIS_API_KEY environment variable not set")

        # Use MoralisClient with host URL
        moralis_client = MoralisClient(api_key=api_key, host="https://deep-index.moralis.io/api/v2.2")
        self.wallets_api = moralis_client.wallets_api
        self.nft_api = moralis_client.nft_api

        logger.debug("Initialized wallet analyzer")

    def analyze(self, address: str) -> Dict:
        """Main entry point for wallet analysis."""
        try:
            if not address:
                raise ValueError("Empty wallet address provided")

            logger.info(f"Starting analysis for wallet: {address}")
            self.address = address.lower()

            # Get all relevant data
            wallet_data = self._fetch_wallet_data()

            # Calculate metrics
            logger.debug("Calculating metrics...")
            metrics = self._calculate_metrics(wallet_data)

            logger.debug("=== Detailed Metrics ===")
            for category, data in metrics.items():
                logger.debug(f"{category}:")
                logger.debug(f"  {data}")

            # Calculate scores
            logger.debug("Calculating scores...")
            scores = self._calculate_scores(metrics)

            # Determine persona
            logger.debug("Determining persona...")
            persona = self._determine_persona(scores)

            logger.info("=== Analysis Complete ===")
            logger.info(f"Determined Persona: {PERSONAS[persona]['name']}")
            logger.info("Scores:")
            for key, value in scores.items():
                logger.info(f"  {key}: {value:.2f}")

            # Format PnL data nicely
            if metrics.get("pnl"):
                logger.info("\nToken Trading Activity:")
                for token in metrics["pnl"]:
                    logger.info(f"\n  {token.symbol} ({token.name}):")
                    logger.info(f"    Total Invested: ${float(token.total_usd_invested):.2f}")
                    logger.info(f"    Tokens Bought: {float(token.total_tokens_bought):.2f}")
                    logger.info(f"    Average Buy Price: ${float(token.avg_buy_price_usd):.6f}")
                    logger.info(f"    Number of Trades: {token.count_of_trades}")
                    if float(token.total_tokens_sold) > 0:
                        logger.info(f"    Tokens Sold: {float(token.total_tokens_sold):.2f}")
                        logger.info(f"    Average Sell Price: ${float(token.avg_sell_price_usd):.6f}")
                        logger.info(f"    Realized Profit: ${float(token.realized_profit_usd):.2f}")
                        logger.info(f"    ROI: {float(token.realized_profit_percentage):.2f}%")

            return {
                "chain": "evm",
                "persona": PERSONAS[persona]["name"],
                "description": PERSONAS[persona]["description"],
                "image": PERSONAS[persona]["image"],
                "metrics": metrics,
                "scores": scores,
                "recommendations": PERSONAS[persona]["recommendations"],
            }

        except Exception as e:
            logger.error(f"Error analyzing wallet {address}: {str(e)}")
            raise

    def _fetch_wallet_data(self) -> Dict:
        """Fetch all relevant wallet data."""
        logger.debug(f"Fetching data for wallet: {self.address}")

        # Set specific date range for 2024
        from_date = str(int(datetime(2024, 1, 1).timestamp()))
        to_date = str(int(datetime(2024, 12, 28).timestamp()))

        logger.debug(f"Date range: {datetime.fromtimestamp(int(from_date))} to {datetime.fromtimestamp(int(to_date))}")

        data = {}
        try:
            # Make sure we're using the correct chain identifier for Base
            chain = "base"  # Moralis might expect a different chain identifier

            # Add debug logging for API responses
            logger.debug("Fetching token balances...")
            data["tokens"] = self.wallets_api.get_wallet_token_balances_price(self.address, chain=chain)
            logger.debug(f"Token balances response: {data['tokens']}")

            logger.debug("Fetching wallet history...")
            data["history"] = self.wallets_api.get_wallet_history(
                self.address, chain=chain, from_date=from_date, to_date=to_date
            )
            logger.debug(f"Wallet history response: {data['history']}")

            logger.debug("Fetching swaps...")
            data["swaps"] = self.wallets_api.get_swaps_by_wallet_address(
                self.address, chain=chain, from_date=from_date, to_date=to_date
            )
            logger.debug(f"Swaps response: {data['swaps']}")

            logger.debug("Fetching profitability...")
            data["profitability"] = self.wallets_api.get_wallet_profitability(self.address, chain=chain)
            logger.debug(f"Profitability response: {data['profitability']}")

            logger.debug("Fetching NFT trades...")
            data["nft_trades"] = self.nft_api.get_nft_trades_by_wallet(
                self.address, chain=chain, from_date=from_date, to_date=to_date
            )
            logger.debug(f"NFT trades response: {data['nft_trades']}")

            logger.debug("Successfully fetched all wallet data")

        except Exception as e:
            logger.error(f"Error fetching wallet data: {str(e)}")
            raise APIError(f"Failed to fetch wallet data: {str(e)}")

        return data

    def _get_nft_trades(self, nft_address: str) -> List[Dict]:
        """Get NFT trading activity for a specific collection."""
        url = f"{self.base_url}/nft/{nft_address}/trades"
        response = requests.get(url, headers=self.headers)
        return response.json().get("result", [])

    def _get_token_price_at_time(self, token_address: str, timestamp: str) -> float:
        """Get historical token price."""
        url = f"{self.base_url}/erc20/{token_address}/price"
        params = {"timestamp": timestamp}
        response = requests.get(url, headers=self.headers, params=params)
        return response.json().get("usdPrice", 0)

    def _calculate_metrics(self, data: dict) -> dict:
        """Calculate metrics from wallet data."""
        logger.debug("Calculating metrics...")

        try:
            # Get transaction patterns
            transaction_patterns = self._analyze_transaction_patterns(data["swaps"])
            logger.debug("Transaction patterns analyzed")

            # Get portfolio composition
            portfolio = self._analyze_portfolio_composition(data["tokens"])
            logger.debug("Portfolio composition analyzed")

            # Get trading behavior
            trading_behavior = self._analyze_trading_behavior(data["history"], data["swaps"])
            logger.debug("Trading behavior analyzed")

            # Get protocol usage
            protocol_usage = self._analyze_protocol_usage(data["swaps"], data["nft_trades"])
            logger.debug("Protocol usage analyzed")

            # Get profitability data
            profitability = data["profitability"]
            pnl = profitability.result if hasattr(profitability, "result") else {}

            metrics = {
                "transaction_patterns": transaction_patterns,
                "portfolio": portfolio,
                "trading_behavior": trading_behavior,
                "protocol_usage": protocol_usage,
                "pnl": pnl,
            }

            logger.debug("=== Detailed Metrics ===")
            for category, data in metrics.items():
                logger.debug(f"{category}:")
                logger.debug(f"  {data}")

            return metrics

        except Exception as e:
            logger.error(f"Error calculating metrics: {str(e)}")
            raise WalletAnalyzerError(f"Metrics calculation failed: {str(e)}")

    def _analyze_transaction_patterns(self, swaps: List[Dict]) -> Dict:
        """Analyze transaction frequency and sizes."""
        try:
            logger.debug(f"Analyzing {len(swaps)} swap transactions")

            if not swaps:
                logger.debug("No swaps found")
                return {
                    "frequency": 0,
                    "avg_size": 0,
                    "size_distribution": {
                        "micro": 0,  # < $100
                        "small": 0,  # $100-$1k
                        "medium": 0,  # $1k-$10k
                        "large": 0,  # $10k-$100k
                        "whale": 0,  # > $100k
                    },
                }

            # Extract USD values from swaps
            amounts = []
            for swap in swaps:
                # Handle different possible formats from Moralis
                if isinstance(swap, dict):
                    usd_value = swap.get("usd_value") or swap.get("totalValueUsd") or 0
                else:
                    usd_value = 0
                amounts.append(float(usd_value))

            # Calculate metrics
            avg_size = sum(amounts) / len(amounts) if amounts else 0

            # Categorize transaction sizes
            size_distribution = {"micro": 0, "small": 0, "medium": 0, "large": 0, "whale": 0}

            for amount in amounts:
                if amount < 100:
                    size_distribution["micro"] += 1
                elif amount < 1000:
                    size_distribution["small"] += 1
                elif amount < 10000:
                    size_distribution["medium"] += 1
                elif amount < 100000:
                    size_distribution["large"] += 1
                else:
                    size_distribution["whale"] += 1

            # Convert to percentages
            total = len(amounts)
            if total > 0:
                for key in size_distribution:
                    size_distribution[key] = (size_distribution[key] / total) * 100

            return {"frequency": len(swaps), "avg_size": avg_size, "size_distribution": size_distribution}

        except Exception as e:
            logger.error(f"Error in transaction pattern analysis: {str(e)}")
            raise WalletAnalyzerError(f"Transaction analysis failed: {str(e)}")

    def _analyze_portfolio_composition(self, tokens: List[Dict]) -> Dict:
        """Analyze portfolio composition and diversity."""
        try:
            logger.debug(f"Analyzing portfolio composition for {len(tokens)} tokens")

            if not tokens or not isinstance(tokens, list):
                logger.debug("No valid tokens found")
                return {"total_value": 0, "token_count": 0, "diversity_score": 0, "top_holdings": []}

            # Ensure each token is a dictionary
            valid_tokens = []
            for token in tokens:
                if not isinstance(token, dict):
                    logger.warning(f"Invalid token data format: {token}")
                    continue

                if token.get("usd_price") and token.get("balance"):
                    try:
                        usd_value = float(token.get("usd_value", 0))
                        if usd_value > 0:
                            valid_tokens.append(
                                {
                                    "symbol": token.get("symbol", "UNKNOWN"),
                                    "value": usd_value,
                                    "percentage": float(token.get("portfolio_percentage", 0)),
                                }
                            )
                    except (ValueError, TypeError) as e:
                        logger.warning(f"Error processing token value: {e}")
                        continue

            # Calculate portfolio metrics
            total_value = sum(h["value"] for h in valid_tokens)
            token_count = len(valid_tokens)

            # Sort holdings by value
            valid_tokens.sort(key=lambda x: x["value"], reverse=True)

            # Calculate diversity score
            diversity_score = 0
            if token_count > 1:
                try:
                    percentages = [h["percentage"] for h in valid_tokens]
                    max_entropy = math.log(token_count)
                    current_entropy = -sum((p / 100) * math.log(p / 100) for p in percentages if p > 0)
                    diversity_score = (current_entropy / max_entropy) * 100 if max_entropy > 0 else 0
                except (ValueError, TypeError) as e:
                    logger.warning(f"Error calculating diversity score: {e}")

            return {
                "total_value": total_value,
                "token_count": token_count,
                "diversity_score": diversity_score,
                "top_holdings": valid_tokens[:5],  # Top 5 holdings
            }

        except Exception as e:
            logger.error(f"Error in portfolio composition analysis: {str(e)}")
            raise WalletAnalyzerError(f"Portfolio analysis failed: {str(e)}")

    def _analyze_trading_behavior(self, transfers: List[Dict], swaps: List[Dict]) -> Dict:
        """Analyze trading behavior from transfers and swaps."""
        try:
            logger.debug(f"Analyzing trading behavior from {len(transfers)} transfers and {len(swaps)} swaps")

            # Initialize metrics
            total_transactions = len(transfers) + len(swaps)
            if total_transactions == 0:
                return {
                    "transaction_count": 0,
                    "avg_transaction_value": 0,
                    "trading_frequency": 0,
                    "largest_transaction": 0,
                    "most_traded_tokens": [],
                }

            # Process all transactions chronologically
            all_transactions = []

            for tx in transfers:
                if isinstance(tx, dict) and "block_timestamp" in tx:
                    try:
                        timestamp = datetime.fromisoformat(tx["block_timestamp"].replace("Z", "+00:00"))
                        value = float(tx.get("value", 0))
                        token_symbol = tx.get("token_symbol", "Unknown")
                        all_transactions.append(
                            {"timestamp": timestamp, "value": value, "token": token_symbol, "type": "transfer"}
                        )
                    except (ValueError, AttributeError) as e:
                        logger.warning(f"Error processing transfer: {e}")
                        continue

            for swap in swaps:
                if isinstance(swap, dict) and "block_timestamp" in swap:
                    try:
                        timestamp = datetime.fromisoformat(swap["block_timestamp"].replace("Z", "+00:00"))
                        value = float(swap.get("usd_value", 0))
                        token_in = swap.get("token_in_symbol", "Unknown")
                        token_out = swap.get("token_out_symbol", "Unknown")
                        all_transactions.append(
                            {"timestamp": timestamp, "value": value, "token": f"{token_in}/{token_out}", "type": "swap"}
                        )
                    except (ValueError, AttributeError) as e:
                        logger.warning(f"Error processing swap: {e}")
                        continue

            if not all_transactions:
                return {
                    "transaction_count": 0,
                    "avg_transaction_value": 0,
                    "trading_frequency": 0,
                    "largest_transaction": 0,
                    "most_traded_tokens": [],
                }

            # Sort transactions by timestamp
            all_transactions.sort(key=lambda x: x["timestamp"])

            # Calculate metrics
            total_value = sum(tx["value"] for tx in all_transactions)
            avg_value = total_value / len(all_transactions) if all_transactions else 0
            largest_tx = max(all_transactions, key=lambda x: x["value"])["value"] if all_transactions else 0

            # Calculate trading frequency (avg time between transactions)
            if len(all_transactions) > 1:
                time_diffs = []
                for i in range(1, len(all_transactions)):
                    diff = (all_transactions[i]["timestamp"] - all_transactions[i - 1]["timestamp"]).total_seconds()
                    time_diffs.append(diff)
                avg_time_between = sum(time_diffs) / len(time_diffs) if time_diffs else 0
                trading_frequency = 86400 / avg_time_between if avg_time_between > 0 else 0  # trades per day
            else:
                trading_frequency = 0

            # Find most traded tokens
            token_counts = Counter(tx["token"] for tx in all_transactions)
            most_traded = token_counts.most_common(5)

            return {
                "transaction_count": len(all_transactions),
                "avg_transaction_value": avg_value,
                "trading_frequency": trading_frequency,
                "largest_transaction": largest_tx,
                "most_traded_tokens": [{"symbol": token, "count": count} for token, count in most_traded],
            }

        except Exception as e:
            logger.error(f"Error in trading behavior analysis: {str(e)}")
            raise WalletAnalyzerError(f"Trading analysis failed: {str(e)}")

    def _analyze_protocol_usage(self, swaps, nft_trades):
        """Analyze protocol usage from swaps and NFT trades."""
        logger.debug("Analyzing protocol usage...")

        try:
            # Convert nft_trades to list if it's a tuple
            if isinstance(nft_trades, tuple):
                nft_trades = list(nft_trades)

            # Get marketplace usage from NFT trades
            nft_marketplace_usage = Counter()
            for trade in nft_trades:
                if isinstance(trade, dict) and trade.get("marketplace"):
                    nft_marketplace_usage[trade["marketplace"]] += 1

            # Get DEX usage from swaps
            dex_usage = Counter()
            for swap in swaps:
                if isinstance(swap, dict) and swap.get("dex"):
                    dex_usage[swap["dex"]] += 1

            return {"nft_marketplaces": dict(nft_marketplace_usage), "dexes": dict(dex_usage)}

        except Exception as e:
            logger.error(f"Error analyzing protocol usage: {str(e)}")
            raise WalletAnalyzerError(f"Protocol analysis failed: {str(e)}")

    def _calculate_scores(self, metrics: Dict) -> Dict[str, float]:
        """Calculate various scores based on wallet metrics."""
        try:
            logger.debug("Calculating behavioral scores")

            # Trading activity score (40% weight)
            trading_score = (
                min(metrics["trading_behavior"]["transaction_count"] / 50, 1) * 0.4  # Changed from trade_count
                + min(metrics["trading_behavior"]["trading_frequency"] / 5, 1) * 0.3
                + min(metrics["portfolio"]["token_count"] / 10, 1) * 0.3
            )

            # Portfolio management score (30% weight)
            portfolio_score = (
                min(metrics["portfolio"]["diversity_score"], 1) * 0.5
                + min(len(metrics["portfolio"]["top_holdings"]) / 5, 1) * 0.5
            )

            # Protocol engagement score (30% weight)
            protocol_count = len(metrics["protocol_usage"]["dexes"]) + len(
                metrics["protocol_usage"]["nft_marketplaces"]
            )
            protocol_score = min(protocol_count / 5, 1)

            return {
                "trading_score": trading_score,
                "portfolio_score": portfolio_score,
                "protocol_score": protocol_score,
                "overall_score": (trading_score * 0.4 + portfolio_score * 0.3 + protocol_score * 0.3),
            }

        except KeyError as e:
            logger.error(f"Missing metric in calculation: {str(e)}")
            raise DataValidationError(f"Invalid metric structure: {str(e)}")
        except Exception as e:
            logger.error(f"Error calculating scores: {str(e)}")
            raise WalletAnalyzerError(f"Score calculation failed: {str(e)}")

    def _determine_persona(self, scores: Dict[str, float]) -> str:
        """Determine the wallet persona based on behavioral scores."""
        try:
            logger.debug("=== Score Analysis ===")
            logger.debug(f"trading_score: {scores['trading_score']:.2f}")
            logger.debug(f"portfolio_score: {scores['portfolio_score']:.2f}")
            logger.debug(f"protocol_score: {scores['protocol_score']:.2f}")
            logger.debug(f"overall_score: {scores['overall_score']:.2f}")

            # If there's almost no activity, they're still a casual_investor
            # but we'll let the UI layer know through the metrics
            if scores["overall_score"] < 0.1:
                logger.info("Low activity detected - new or inactive wallet for 2024")
                return "casual_investor"

            # High risk, high activity -> degen_trader
            if scores["trading_score"] > 0.7 and scores["portfolio_score"] > 0.3:
                return "degen_trader"

            # High portfolio diversity, moderate trading -> smart_money
            elif scores["portfolio_score"] > 0.6 and scores["protocol_score"] > 0.4:
                return "smart_money"

            # High protocol score, focused on DeFi -> defi_explorer
            elif scores["protocol_score"] > 0.5:
                return "defi_explorer"

            # Low trading, high holding -> diamond_hands
            elif scores["trading_score"] < 0.3 and scores["portfolio_score"] > 0.4:
                return "diamond_hands"

            # Default to casual investor
            else:
                return "casual_investor"

        except KeyError as e:
            logger.error(f"Missing score component: {str(e)}")
            raise DataValidationError(f"Invalid score structure: {str(e)}")
        except Exception as e:
            logger.error(f"Error determining persona: {str(e)}")
            raise WalletAnalyzerError(f"Persona determination failed: {str(e)}")

    def _analyze_swaps(self, swaps: list) -> dict:
        """Analyze swap transactions."""
        logger.debug(f"Analyzing {len(swaps)} swap transactions")

        try:
            total_volume_usd = 0
            token_counts = Counter()

            for swap in swaps:
                # Get USD value if available
                usd_value = swap.get("usd_value", 0)
                total_volume_usd += float(usd_value) if usd_value else 0

                # Count token occurrences
                token_in = swap.get("token_in", {}).get("symbol")
                token_out = swap.get("token_out", {}).get("symbol")
                if token_in:
                    token_counts[token_in] += 1
                if token_out:
                    token_counts[token_out] += 1

            # Calculate average swap size
            avg_swap_size = total_volume_usd / len(swaps) if swaps else 0

            # Get most swapped token
            most_swapped = token_counts.most_common(1)[0][0] if token_counts else None

            return {
                "total_swaps": len(swaps),
                "total_volume_usd": total_volume_usd,
                "avg_swap_size_usd": avg_swap_size,
                "most_swapped_token": most_swapped,
            }

        except Exception as e:
            logger.error(f"Error analyzing swaps: {str(e)}")
            raise WalletAnalyzerError(f"Swap analysis failed: {str(e)}")
