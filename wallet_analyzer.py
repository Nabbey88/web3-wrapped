import logging
import os
from datetime import datetime, timedelta
from time import sleep
from typing import Dict

import requests
from dotenv import load_dotenv

from personas import PERSONAS

load_dotenv()

logger = logging.getLogger(__name__)


class WalletAnalyzer:
    """Tool for analyzing crypto wallet behavior and determining personas."""

    def __init__(self):
        self.etherscan_key = os.getenv("ETHERSCAN_API_KEY")
        if not self.etherscan_key:
            logger.error("ETHERSCAN_API_KEY not found in environment variables")
            raise ValueError("ETHERSCAN_API_KEY not found")

    def analyze(self, address: str) -> Dict:
        """
        Main entry point for wallet analysis.
        To be used as an agent tool via: analyze_wallet(address: str)
        """
        try:
            if not address:
                raise ValueError("Empty wallet address provided")

            logger.info(f"Analyzing wallet: {address}")
            self.address = address.lower()
            chain_type = "eth" if address.startswith("0x") else "solana"

            tx_metrics = self.get_transaction_metrics()
            holdings = self.get_token_holdings()

            scores = self._calculate_scores(tx_metrics, holdings)

            logger.info(f"Calculated scores: {scores}")  # Debug scores
            logger.info(f"Transaction metrics: {tx_metrics}")  # Debug metrics
            logger.info(f"Holdings: {holdings}")  # Debug holdings

            persona = self._determine_persona(scores)
            logger.info(f"Determined persona: {PERSONAS[persona]['name']}")

            return {
                "chain": chain_type,
                "persona": PERSONAS[persona]["name"],
                "description": PERSONAS[persona]["description"],
                "image": PERSONAS[persona]["image"],
                "metrics": {**tx_metrics, **holdings},
                "scores": scores,
                "recommendations": PERSONAS[persona]["recommendations"],
            }
        except Exception as e:
            logger.error(f"Error analyzing wallet {address}: {str(e)}")
            raise

    def get_transaction_metrics(self) -> Dict:
        """Get transaction metrics from Etherscan/Solana."""
        try:
            if self.address.startswith("0x"):
                # Get normal transactions
                tx_url = f"https://api.etherscan.io/api?module=account&action=txlist&address={self.address}&startblock=0&endblock=99999999&sort=desc&apikey={self.etherscan_key}"
                # Get token transfers
                token_url = f"https://api.etherscan.io/api?module=account&action=tokentx&address={self.address}&startblock=0&endblock=99999999&sort=desc&apikey={self.etherscan_key}"

                tx_response = requests.get(tx_url, timeout=10)
                token_response = requests.get(token_url, timeout=10)

                tx_data = tx_response.json()
                token_data = token_response.json()

                if tx_data.get("status") != "1" or token_data.get("status") != "1":
                    raise ValueError(f"Etherscan API error: {tx_data.get('message')} or {token_data.get('message')}")

                txs = tx_data["result"]
                token_txs = token_data["result"]

                thirty_days_ago = datetime.now() - timedelta(days=30)
                recent_txs = [tx for tx in txs if int(tx["timeStamp"]) > thirty_days_ago.timestamp()]
                recent_token_txs = [tx for tx in token_txs if int(tx["timeStamp"]) > thirty_days_ago.timestamp()]

                # Track protocol interactions
                defi_protocols = {
                    "0x7a250d5630B4cF539739dF2C5dAcb4c659F2488D": "Uniswap",
                    "0x68b3465833fb72A70ecDF485E0e4C7bD8665Fc45": "Uniswap V3",
                    "0x00000000219ab540356cBB839Cbe05303d7705Fa": "ETH2 Staking",
                    # Add more protocols as needed
                }

                protocol_interactions = {}
                for tx in recent_txs:
                    if tx["to"] in defi_protocols:
                        protocol = defi_protocols[tx["to"]]
                        protocol_interactions[protocol] = protocol_interactions.get(protocol, 0) + 1

                return {
                    "frequency": len(recent_txs) / 30,
                    "avg_size": sum(float(tx["value"]) for tx in recent_txs) / len(recent_txs) if recent_txs else 0,
                    "token_tx_frequency": len(recent_token_txs) / 30,
                    "protocol_usage": protocol_interactions,
                    "unique_protocols": len(protocol_interactions),
                }
            else:
                logger.warning("Solana implementation using placeholder values")
                return {"frequency": 1.0, "avg_size": 1.0, "avg_hold_time": 30}

        except requests.RequestException as e:
            logger.error(f"API request failed: {str(e)}")
            raise
        except (KeyError, ValueError) as e:
            logger.error(f"Data processing error: {str(e)}")
            raise

    def get_token_holdings(self) -> Dict:
        """Get token holdings from DeBank API."""
        try:
            headers = {"Accept": "application/json", "AccessKey": os.getenv("DEBANK_API_KEY")}
            url = f"https://api.debank.com/token/balance_list?user_addr={self.address}"
            max_retries = 3
            for attempt in range(max_retries):
                response = requests.get(url, headers=headers, timeout=10)
                if response.status_code == 429:  # Too Many Requests
                    sleep(2**attempt)  # Exponential backoff
                    continue
                response.raise_for_status()
                break
            tokens = response.json().get("data", [])

            stable_value = sum(token["price"] * token["amount"] for token in tokens if token.get("is_stable", False))
            total_value = sum(token["price"] * token["amount"] for token in tokens)

            logger.info(f"Found {len(tokens)} tokens")
            return {
                "stable_ratio": stable_value / total_value if total_value else 0,
                "token_diversity": len(tokens),
                "total_value": total_value,
            }
        except (requests.RequestException, KeyError, ValueError) as e:
            logger.warning(f"Failed to get token holdings: {str(e)}, using fallback values")
            return {"stable_ratio": 0.5, "token_diversity": 1, "total_value": 0}

    def _calculate_scores(self, tx_metrics: Dict, holdings: Dict) -> Dict:
        # Transaction patterns
        activity_score = (
            min(tx_metrics["frequency"] / 3, 1) * 0.6  # Normal transactions
            + min(tx_metrics["token_tx_frequency"] / 5, 1) * 0.4  # Token transactions
        )

        # Portfolio composition
        portfolio_score = (1 - holdings["stable_ratio"]) * 0.5 + min(  # Risk from non-stable assets
            holdings["token_diversity"] / 15, 1
        ) * 0.5  # Diversity score

        # Protocol usage
        protocol_score = min(tx_metrics.get("unique_protocols", 0) / 5, 1)  # >5 protocols = max

        return {
            "risk_appetite": portfolio_score,
            "activity_level": activity_score,
            "protocol_usage": protocol_score,
            "portfolio_diversity": holdings["token_diversity"] / 10,
        }

    def _determine_persona(self, scores: Dict) -> str:
        logger.info("Detailed scores:")
        for key, value in scores.items():
            logger.info(f"{key}: {value:.2f}")

        # Smart Money: High protocol usage, diverse portfolio, moderate to high activity
        if scores["protocol_usage"] > 0.6 and scores["portfolio_diversity"] > 0.5 and scores["activity_level"] > 0.4:
            return "smart_money"

        # Degen: Very active, high risk, doesn't matter about protocols
        elif scores["activity_level"] > 0.7 and scores["risk_appetite"] > 0.7:
            return "degen_trader"

        # DeFi Explorer: Moderate protocol usage, moderate activity
        elif scores["protocol_usage"] > 0.4 and scores["activity_level"] > 0.3:
            return "defi_explorer"

        # Diamond Hands: Low activity, moderate portfolio diversity
        elif scores["activity_level"] < 0.3 and scores["portfolio_diversity"] > 0.3:
            return "diamond_hands"

        # Default: Casual Investor
        return "casual_investor"
