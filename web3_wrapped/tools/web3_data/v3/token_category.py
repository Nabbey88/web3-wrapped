import requests
from typing import List, Dict, Optional
from functools import lru_cache
import aiohttp
import os
import logging
from web3_wrapped.tools.web3_data.v3.category_store import TokenCategoryStore

COINGECKO_API_KEY = os.getenv("COINGECKO_API_KEY")
log_level = os.getenv("LOG_LEVEL", "INFO")
logging.basicConfig(
    level=getattr(logging, log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

class TokenCategory:
    def __init__(self, token_category_store: TokenCategoryStore = None):
        self.api_key = COINGECKO_API_KEY
        self.base_url = "https://pro-api.coingecko.com/api/v3"
        self.token_category_store = token_category_store
        self._cache = {}  # In-memory cache
        logger.info(f"Initialized TokenCategory with store: {token_category_store is not None}")
        
    async def get_token_categories(self, network_id: str, token_address: str) -> Optional[List[str]]:
        """
        Fetch token categories from CoinGecko API with caching.
        
        Args:
            network_id (str): Network identifier (e.g., 'solana', 'ethereum')
            token_address (str): Token contract address
            
        Returns:
            List[str]: List of token categories or None if the request fails
        """
        cache_key = f"{network_id}:{token_address}"
        
        # Check in-memory cache first
        if cache_key in self._cache:
            logger.info(f"Cache hit for {cache_key}")
            return self._cache[cache_key]

        try:
            if self.token_category_store:
                logger.info(f"Checking category store for {cache_key}")
                category_from_store = await self.token_category_store.get_token_category(token_address, network_id)
                if category_from_store:
                    logger.info(f"Found categories in store for {cache_key}: {category_from_store}")
                    self._cache[cache_key] = category_from_store
                    return category_from_store
            
            logger.info(f"Fetching categories from CoinGecko API for {cache_key}")
            url = f"{self.base_url}/onchain/networks/{network_id}/tokens/{token_address}/info"
            headers = {
                'accept': 'application/json',
                'x-cg-pro-api-key': self.api_key
            }
            
            async with aiohttp.ClientSession() as session:
                async with session.get(url, headers=headers) as response:
                    if response.status != 200:
                        logger.warning(f"Failed to fetch categories for {cache_key}. Status: {response.status}")
                        return None
                    
                    data = await response.json()
                    categories = data['data']['attributes']['categories']
                    logger.info(f"Retrieved categories for {cache_key}: {categories}")
                    
                    if self.token_category_store:
                        logger.info(f"Storing categories for {cache_key}")
                        await self.token_category_store.insert_token_category(token_address, categories, network_id)
                    
                    # Cache the result
                    self._cache[cache_key] = categories
                    return categories
            
        except Exception as e:
            logger.error(f"Error fetching token categories for {cache_key}: {str(e)}")
            return None
