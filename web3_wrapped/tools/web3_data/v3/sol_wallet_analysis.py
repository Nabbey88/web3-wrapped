import json
from decimal import Decimal
import requests
from typing import Dict, Any
from web3_wrapped.tools.web3_data.v3.token_category import TokenCategory
from collections import defaultdict
import asyncio
import aiohttp
import os
import logging
log_level = os.getenv("LOG_LEVEL", "INFO")
logging.basicConfig(
    level=getattr(logging, log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


MORALIS_API_KEY = os.getenv("MORALIS_API_KEY")
SOLSCAN_API_KEY = os.getenv("SOLSCAN_API_KEY")

class SolanaTokenTradeAnalyzer:
    def __init__(self, wallet_address: str, token_category_client: TokenCategory = None):
        """Initialize analyzer with a wallet address and token category client.
        
        Args:
            wallet_address (str): The wallet address to analyze
            token_category_client (TokenCategory, optional): Instance of TokenCategory class.
                                If None, a new instance will be created.
        """
        self.wallet_address = wallet_address
        self.token_category_client = token_category_client or TokenCategory()
        self.timeline_categories = defaultdict(list)
        self.data = None
        self.metadata = {}
        self.portfolio = None

    async def fetch_portfolio(self) -> bool:
        """Fetch current portfolio data from Moralis API.
        
        Returns:
            bool: True if data was fetched successfully, False otherwise
        """
        logger.info(f"Fetching portfolio data for wallet: {self.wallet_address}")
        url = f"https://solana-gateway.moralis.io/account/mainnet/{self.wallet_address}/portfolio"
        headers = {
            "accept": "application/json",
            "X-API-Key": MORALIS_API_KEY
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, headers=headers) as response:
                    if response.status == 200:
                        self.portfolio = await response.json()
                        logger.info("Successfully fetched portfolio data")
                        return True
                    logger.error(f"Failed to fetch portfolio data. Status code: {response.status}")
                    return False
        except Exception as e:
            logger.error(f"Error fetching portfolio: {e}")
            return False

    async def analyze_trades_async(self):
        """Asynchronously fetch both trades and portfolio data, then analyze."""
        # Create tasks for both API calls
        trade_task = asyncio.create_task(self.fetch_wallet_trades_async())
        portfolio_task = asyncio.create_task(self.fetch_portfolio())
        
        # Wait for both tasks to complete
        await asyncio.gather(trade_task, portfolio_task)
        
        return await self.analyze_trades()

    async def fetch_wallet_trades_async(self) -> bool:
        """Async version of fetch_wallet_trades."""
        logger.info(f"Fetching trade history for wallet: {self.wallet_address}")
        url = "https://pro-api.solscan.io/v2.0/token/defi/activities"
        headers = {
            "token": SOLSCAN_API_KEY
        }
        
        all_data = []
        unique_tokens = {}
        page = 1
        page_size = 100
        
        async with aiohttp.ClientSession() as session:
            while True:
                logger.info(f"Fetching page {page} of trade history")
                params = {
                    "address": self.wallet_address,
                    "activity_type[]": ["ACTIVITY_TOKEN_SWAP", "ACTIVITY_AGG_TOKEN_SWAP"],
                    "page": page,
                    "page_size": page_size,
                    "sort_by": "block_time",
                    "sort_order": "desc"
                }
                
                try:
                    async with session.get(url, params=params, headers=headers) as response:
                        if response.status != 200:
                            logger.error(f"Failed to fetch trades. Status code: {response.status}")
                            return False
                        
                        response_data = await response.json()
                        
                        if not response_data.get("success", False):
                            logger.error("API returned unsuccessful response")
                            return False
                        
                        current_data = response_data.get("data", [])
                        all_data.extend(current_data)
                        
                        current_tokens = response_data.get("metadata", {}).get("tokens", {})
                        unique_tokens.update(current_tokens)
                        
                        logger.info(f"Retrieved {len(current_data)} trades from page {page}")
                        
                        if len(current_data) < page_size:
                            break
                            
                        page += 1
                        
                except Exception as e:
                    logger.error(f"Error fetching trade data: {e}")
                    return False
        
        logger.info(f"Successfully fetched {len(all_data)} total trades")
        self.data = all_data
        self.metadata = {"tokens": unique_tokens}
        return True

    async def analyze_trades(self):
        """Analyze trades for the wallet and compare with current portfolio."""
        if self.data is None:
            logger.warning("No trade data available for analysis")
            return None
        
        logger.info("Starting trade analysis")
        # Create a defaultdict to store categories and tokens by date
        timeline_data = defaultdict(lambda: {'categories': [], 'tokens': set()})
        
        # Track token volumes
        token_volumes = defaultdict(Decimal)
        tokens_metadata = self.metadata.get('tokens', {})
        
        # Process each transaction chronologically
        for tx in self.data:
            date = tx['time'].split('T')[0]
            trade_value = Decimal(str(tx.get('value', 0)))  # USD value of the trade
            
            router = tx['routers']
            token1_address = router['token1']
            token2_address = router['token2']
            
            # Get token data
            token1_data = tokens_metadata.get(token1_address, {})
            token2_data = tokens_metadata.get(token2_address, {})
            
            # Process both tokens in the trade
            for token_address, token_data in [(token1_address, token1_data), (token2_address, token2_data)]:
                if 'token_symbol' in token_data:
                    symbol = token_data['token_symbol'].upper()
                    timeline_data[date]['tokens'].add(symbol)
                    token_volumes[symbol] += trade_value
                
                # Get categories for token
                try:
                    categories = await self.token_category_client.get_token_categories('solana', token_address)
                    if categories:
                        timeline_data[date]['categories'].extend(
                            category for category in categories 
                            if category not in timeline_data[date]['categories']
                        )
                except Exception as e:
                    print(f"Error fetching categories for token {token_address}: {e}")
                    continue

        # Sort tokens by volume
        sorted_tokens = sorted(
            token_volumes.items(),
            key=lambda x: x[1],
            reverse=True
        )

        # Get current portfolio tokens
        current_portfolio_tokens = set()
        if self.portfolio:
            for token in self.portfolio.get('tokens', []):
                current_portfolio_tokens.add(token['symbol'].upper())
            
            # Add SOL if there's a native balance
            if self.portfolio.get('nativeBalance', {}).get('solana'):
                current_portfolio_tokens.add('SOL'.upper())

        tokens_traded = [token for token, volume in sorted_tokens]
        
        # Define tokens to exclude from holdings/dumped analysis
        excluded_tokens = {'SOL', 'USDC', 'USDT'}
        
        # Filter tokens into dumped and holding lists while preserving volume order
        # Exclude common tokens like SOL, USDC, USDT and limit to top 5
        dumped_tokens = [
            token for token in tokens_traded 
            if token not in current_portfolio_tokens and token not in excluded_tokens
        ][:5]  # Limit to top 5
        
        holding_tokens = [
            token for token in tokens_traded 
            if token in current_portfolio_tokens and token not in excluded_tokens
        ][:5]  # Limit to top 5
        
        logger.info(f"Analyzed {len(self.data)} transactions across {len(timeline_data)} days")
        logger.info(f"Found {len(token_volumes)} unique tokens traded")
        
        logger.info("Analysis completed successfully")
        return {
            'timeline': {
                date: {
                    'categories': data['categories'],
                    'tokens': sorted(data['tokens'])
                }
                for date, data in timeline_data.items()
            },
            'tokens_traded': tokens_traded,
            'dumped_tokens': dumped_tokens,
            'holding_tokens': holding_tokens
        }


def print_analysis(analysis_data):
    print("\n=== Token Trading Analysis ===\n")
    
    if not analysis_data:
        print("No trading activity found.")
        return

    # Print token volumes
    print("Tokens Traded:")
    print("-" * 50)
    for token in analysis_data['tokens_traded']:
        print(f"  • {token}")
    
    print("\n=== Daily Timeline Analysis ===\n")
    
    # Add printing of dumped tokens
    if 'dumped_tokens' in analysis_data:
        print("\nDumped Tokens (traded but not in current portfolio):")
        print("-" * 50)
        if analysis_data['dumped_tokens']:
            for token in analysis_data['dumped_tokens']:
                print(f"  • {token}")
        else:
            print("  No dumped tokens found")

    # After printing dumped tokens...
    if 'holding_tokens' in analysis_data:
        print("\nHolding Tokens (traded and still in portfolio):")
        print("-" * 50)
        if analysis_data['holding_tokens']:
            for token in analysis_data['holding_tokens']:
                print(f"  • {token}")
        else:
            print("  No holding tokens found")
    # Sort dates chronologically
    timeline_data = analysis_data['timeline']
    sorted_dates = sorted(timeline_data.keys())
    
    for date in sorted_dates:
        data = timeline_data[date]
        categories = data['categories']
        tokens = data['tokens']
        
        print(f"\nDate: {date}")
        print("-" * 50)
        
        # Print tokens traded
        print("Tokens Traded:")
        if tokens:
            for token in tokens:
                print(f"  • {token}")
        else:
            print("  No token symbols found")
            
        # Print categories
        print("\nToken Categories:")
        if categories:
            for category in sorted(categories):
                print(f"  • {category}")
        else:
            print("  No categories found for tokens traded on this day")


async def analyze_wallet_async():
    logger.info("Starting wallet analysis tool")
    token_category_client = TokenCategory()
    
    while True:
        wallet_address = input("\nEnter wallet address (or 'q' to quit): ").strip()
        
        if wallet_address.lower() == 'q':
            logger.info("User requested to quit")
            break
        
        logger.info(f"Analyzing wallet: {wallet_address}")
        analyzer = SolanaTokenTradeAnalyzer(wallet_address, token_category_client)
        timeline_results = await analyzer.analyze_trades_async()
        
        if timeline_results is None:
            logger.error("Failed to analyze wallet")
            print("Failed to fetch wallet data. Please try again.")
            continue
        
        logger.info("Analysis completed, printing results")
        print_analysis(timeline_results)

if __name__ == "__main__":
    print("Welcome to Wallet Trade Analysis")
    print("--------------------------------")
    asyncio.run(analyze_wallet_async())