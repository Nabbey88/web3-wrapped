import asyncio
import logging
import time
from abc import ABC, abstractmethod
from datetime import datetime, timedelta
from typing import Optional, List

import asyncpg

logger = logging.getLogger(__name__)


class TokenCategoryStore(ABC):
    """Abstract base class for token category storage."""

    @abstractmethod
    async def initialize(self) -> None:
        """Initialize the storage."""
        pass

    @abstractmethod
    async def get_token_category(self, token_address: str, network_id: str) -> List[str]:
        """Get a token category from the store."""
        pass

    @abstractmethod
    async def insert_token_category(self, token_address: str, category: List[str], network_id: str) -> None:
        """Insert a token category into the store."""
        pass

    @abstractmethod
    async def exists(self, token_address: str, network_id: str) -> bool:
        """Check if a token exists in the store."""
        pass

# Create an in memory store also that implements the same interface
class InMemoryTokenCategoryStore(TokenCategoryStore):
    """In memory implementation of TokenCategoryStore."""
    def __init__(self):
        self.store = {}

    async def initialize(self) -> None:
        pass
    
    async def get_token_category(self, token_address: str, network_id: str) -> List[str]:
        return self.store.get(token_address, {}).get(network_id, [])

    async def insert_token_category(self, token_address: str, category: List[str], network_id: str) -> None:
        self.store.setdefault(token_address, {})[network_id] = category

    async def exists(self, token_address: str, network_id: str) -> bool:
        return token_address in self.store and network_id in self.store[token_address]

class TokenCategoryStoreImpl(TokenCategoryStore):
    """Implementation of TokenCategoryStore."""

    def __init__(self, db_url: str):
        # Convert SQLAlchemy asyncpg URL to native asyncpg URL if needed
        if db_url.startswith("postgresql+asyncpg://"):
            self.db_url = db_url.replace("postgresql+asyncpg://", "postgresql://")
        else:
            self.db_url = db_url

        self.db_pool = None
        self.last_connection_attempt = 0
        self.connection_retry_delay = 5  # seconds
        self.max_retries = 3


    async def _ensure_connection(self) -> None:
        """Ensure database connection is active and reconnect if needed."""
        try:
            if self.db_pool is None:
                current_time = time.time()
                if current_time - self.last_connection_attempt < self.connection_retry_delay:
                    raise asyncpg.PostgresConnectionError("Too many connection attempts")

                self.last_connection_attempt = current_time
                await self.initialize()
            else:
                # Check if the pool is closed by attempting to acquire a connection
                async with self.db_pool.acquire() as conn:
                    await conn.execute("SELECT 1")  # Simple query to test the connection
        except Exception as e:
            logger.error(f"Failed to ensure database connection: {str(e)}", exc_info=True)
            raise

    async def initialize(self) -> None:
        """Initialize database connection and create tables if needed."""
        logger.info("Initializing PostgreSQL connection...")
        retries = 5
        retry_delay = 5  # seconds

        for attempt in range(retries):
            try:
                if self.db_pool:
                    await self.db_pool.close()

                self.db_pool = await asyncpg.create_pool(
                    self.db_url,
                    min_size=2,
                    max_size=10,
                    command_timeout=60,
                    max_inactive_connection_lifetime=300,
                )

                # Create tables if they don't exist
                async with self.db_pool.acquire() as conn:
                    async with conn.transaction():
                        await conn.execute(
                            """
                            CREATE TABLE IF NOT EXISTS token_categories (
                                token_address TEXT PRIMARY KEY,
                                category TEXT NOT NULL,
                                network_id TEXT NOT NULL,
                                created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
                            );
                            CREATE INDEX IF NOT EXISTS idx_token_address ON token_categories(token_address);
                            CREATE INDEX IF NOT EXISTS idx_network_id ON token_categories(network_id);
                        """
                        )
                logger.info("Database initialization complete")
                return
            except (asyncpg.PostgresConnectionError, asyncpg.CannotConnectNowError) as e:
                if attempt < retries - 1:
                    wait_time = retry_delay * (attempt + 1)
                    logger.warning(
                        f"Database connection attempt {attempt + 1} failed, retrying in {wait_time}s: {str(e)}"
                    )
                    await asyncio.sleep(wait_time)
                else:
                    raise

    async def exists(self, token_address: str, network_id: str) -> bool:
        """Check if a key exists."""
        for attempt in range(self.max_retries):
            try:
                await self._ensure_connection()
                async with self.db_pool.acquire() as conn:
                    async with conn.transaction():
                        result = await conn.fetchval(
                            """
                            SELECT EXISTS(
                                SELECT 1 FROM token_categories 
                                WHERE token_address = $1 AND network_id = $2
                            )
                            """,
                            token_address,
                            network_id,
                        )
                        return result
            except Exception as e:
                if attempt < self.max_retries - 1:
                    logger.warning(f"Database operation failed (attempt {attempt + 1}): {str(e)}")
                    await asyncio.sleep(self.connection_retry_delay)
                else:
                    logger.error("Database operation failed after retries", exc_info=True)
                    return False

    async def insert_token_category(self, token_address: str, category: List[str], network_id: str) -> None:
        """Insert a token category into the store."""
        for attempt in range(self.max_retries):
            try:
                await self._ensure_connection()
                # Convert list to comma-separated string
                category_str = ','.join(category)
                async with self.db_pool.acquire() as conn:
                    async with conn.transaction():
                        await conn.execute(
                            """
                            INSERT INTO token_categories (token_address, category, network_id)
                            VALUES ($1, $2, $3)
                            ON CONFLICT DO NOTHING
                            """,
                            token_address,
                            category_str,  # Store as string
                            network_id,
                        )
                return
            except Exception as e:
                if attempt < self.max_retries - 1:
                    logger.warning(f"Database operation failed (attempt {attempt + 1}): {str(e)}")
                    await asyncio.sleep(self.connection_retry_delay)
                else:
                    raise
    
    async def get_token_category(self, token_address: str, network_id: str) -> List[str]:
        """Get a token category from the store."""
        for attempt in range(self.max_retries):
            try:
                await self._ensure_connection()
                async with self.db_pool.acquire() as conn:
                    async with conn.transaction():
                        result = await conn.fetchval(
                            """
                            SELECT category FROM token_categories 
                            WHERE token_address = $1 AND network_id = $2
                            """,
                            token_address,
                            network_id,
                        )
                        # Convert string back to list, return empty list if None
                        return result.split(',') if result else []
            except Exception as e:
                if attempt < self.max_retries - 1:
                    logger.warning(f"Database operation failed (attempt {attempt + 1}): {str(e)}")
                    await asyncio.sleep(self.connection_retry_delay)
                else:
                    raise
