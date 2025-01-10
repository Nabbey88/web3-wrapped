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
# EVM Wallet Analysis for Base
class EVMTokenTradeAnalyzer:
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
        """Fetch current portfolio data from Moralis API for EVM chains.
        
        Returns:
            bool: True if data was fetched successfully, False otherwise
        """
        url = f"https://deep-index.moralis.io/api/v2.2/{self.wallet_address}/erc20"
        params = {
            "chain": "base"  # Specifying Base chain
        }
        headers = {
            "accept": "application/json",
            "X-API-Key": MORALIS_API_KEY
        }
        
        logger.info(f"Fetching portfolio for wallet {self.wallet_address} on Base chain")
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.get(url, params=params, headers=headers) as response:
                    if response.status == 200:
                        tokens_data = await response.json()
                        logger.info(f"Successfully fetched portfolio with {len(tokens_data)} tokens")
                        
                        # Transform the response to match the expected portfolio format
                        self.portfolio = {
                            "tokens": [
                                {
                                    "symbol": token["symbol"],
                                    "balance": token["balance"],
                                    "decimals": token["decimals"],
                                    "address": token["token_address"],
                                    "name": token["name"],
                                    "possible_spam": token.get("possible_spam", False)
                                }
                                for token in tokens_data
                                # Filter out spam tokens unless you want to include them
                                if not token.get("possible_spam", False)
                            ]
                        }
                        return True
                    else:
                        logger.error(f"Failed to fetch portfolio. Status code: {response.status}")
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
        """Async version of fetch_wallet_trades to get swap data from Moralis API."""
        url = f"https://deep-index.moralis.io/api/v2.2/wallets/{self.wallet_address}/swaps"
        headers = {
            "accept": "application/json",
            "X-API-Key": MORALIS_API_KEY
        }
        
        logger.info(f"Fetching trade history for wallet {self.wallet_address} on Base chain")
        
        all_data = []
        unique_tokens = {}
        params = {
            "chain": "base",
            "fromDate": "1704067200",  # Starting from January 1, 2024
            "order": "DESC"
        }
        
        async with aiohttp.ClientSession() as session:
            while True:
                try:
                    async with session.get(url, params=params, headers=headers) as response:
                        if response.status != 200:
                            logger.error(f"Failed to fetch trades. Status code: {response.status}")
                            return False
                        
                        response_data = await response.json()
                        current_data = response_data.get("result", [])
                        all_data.extend(current_data)
                        
                        logger.info(f"Fetched {len(current_data)} trades. Total trades so far: {len(all_data)}")
                        
                        # Process tokens for metadata
                        for swap in current_data:
                            for token_type in ['bought', 'sold']:
                                token = swap.get(token_type, {})
                                if token and token.get('address'):
                                    unique_tokens[token['address']] = {
                                        'token_symbol': token.get('symbol', ''),
                                        'token_name': token.get('name', ''),
                                        'token_logo': token.get('logo', '')
                                    }
                        
                        # Check if there's more data to fetch
                        cursor = response_data.get("cursor")
                        if not cursor:
                            break
                            
                        # Update params with cursor for next page
                        params["cursor"] = cursor
                        
                except Exception as e:
                    print(f"Error fetching swap data: {e}")
                    return False
        
        self.data = all_data
        self.metadata = {"tokens": unique_tokens}
        return True

    async def analyze_trades(self):
        """Analyze trades for the wallet and compare with current portfolio."""
        if self.data is None:
            logger.warning("No trade data available for analysis")
            return None
            
        logger.info(f"Starting trade analysis for {len(self.data)} transactions")
        
        # Create a defaultdict to store categories and tokens by date
        timeline_data = defaultdict(lambda: {'categories': [], 'tokens': set()})
        
        # Track token volumes
        token_volumes = defaultdict(Decimal)
        
        # Process each transaction chronologically
        for tx in self.data:
            date = tx['blockTimestamp'].split('T')[0]
            trade_value = Decimal(str(tx.get('totalValueUsd', 0)))
            
            # Process bought and sold tokens
            for token_type in ['bought', 'sold']:
                token = tx.get(token_type, {})
                if token:
                    symbol = token.get('symbol', '').upper()
                    if symbol:
                        timeline_data[date]['tokens'].add(symbol)
                        token_volumes[symbol] += trade_value
                    
                    # Get categories for token
                    token_address = token.get('address')
                    if token_address:
                        try:
                            categories = await self.token_category_client.get_token_categories('base', token_address)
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

        tokens_traded = [token for token, volume in sorted_tokens]
        
        # Define tokens to exclude from holdings/dumped analysis
        excluded_tokens = {'ETH', 'WETH', 'USDC', 'USDT'}
        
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
        
        logger.info(f"Analysis complete. Found {len(tokens_traded)} traded tokens, " 
                   f"{len(dumped_tokens)} dumped tokens, {len(holding_tokens)} holding tokens")
        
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
    token_category_client = TokenCategory()
    while True:
        wallet_address = input("\nEnter wallet address (or 'q' to quit): ").strip()
        
        if wallet_address.lower() == 'q':
            break
        
        logger.info(f"Starting analysis for wallet: {wallet_address}")
        
        analyzer = EVMTokenTradeAnalyzer(wallet_address, token_category_client)
        timeline_results = await analyzer.analyze_trades_async()
        
        if timeline_results is None:
            logger.error("Failed to fetch wallet data")
            print("Failed to fetch wallet data. Please try again.")
            continue
            
        logger.info("Analysis completed successfully")
        print_analysis(timeline_results)

if __name__ == "__main__":
    print("Welcome to EVM Wallet Trade Analysis")
    print("--------------------------------")
    asyncio.run(analyze_wallet_async())