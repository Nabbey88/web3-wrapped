import asyncio
import logging
import time
from abc import ABC, abstractmethod
from datetime import datetime, timedelta
from typing import Optional

import asyncpg

logger = logging.getLogger(__name__)


class TweetStore(ABC):
    """Abstract base class for tweet storage."""

    @abstractmethod
    async def initialize(self) -> None:
        """Initialize the storage."""
        pass

    @abstractmethod
    async def is_processed(self, tweet_id: str, conversation_id: str) -> bool:
        """Check if a tweet has been processed."""
        pass

    @abstractmethod
    async def mark_processed(self, tweet_id: str, conversation_id: str, created_at: str) -> None:
        """Mark a tweet as processed."""
        pass

    @abstractmethod
    async def cleanup_old(self) -> None:
        """Clean up old entries."""
        pass

    @abstractmethod
    async def exists(self, key: str) -> bool:
        """Check if a key exists in the store."""
        pass

    @abstractmethod
    async def set(self, key: str, value: str) -> None:
        """Set a key-value pair in the store."""
        pass


class InMemoryTweetStore(TweetStore):
    """In-memory implementation of tweet storage."""

    def __init__(self):
        self.processed_tweets = {}  # Dict of tweet_id/conversation_id to created_at
        self.key_value_store = {}  # Dict for general key-value storage
        self.max_entries = 10000  # Maximum number of entries to store
        self.cleanup_threshold = 7500  # When to trigger cleanup

    async def initialize(self) -> None:
        logger.warning(
            "Using in-memory tweet storage. Processed tweets will be lost on restart! "
            "Maximum entries: %d, cleanup threshold: %d",
            self.max_entries,
            self.cleanup_threshold,
        )

    async def is_processed(self, tweet_id: str, conversation_id: str) -> bool:
        # Check size and cleanup if needed
        if len(self.processed_tweets) > self.cleanup_threshold:
            await self.cleanup_old()
        return tweet_id in self.processed_tweets or conversation_id in self.processed_tweets

    async def mark_processed(self, tweet_id: str, conversation_id: str, created_at: str) -> None:
        # If we're at max capacity, force a cleanup
        if len(self.processed_tweets) >= self.max_entries:
            await self.cleanup_old()

        self.processed_tweets[tweet_id] = created_at
        self.processed_tweets[conversation_id] = created_at

    async def exists(self, key: str) -> bool:
        """Check if a key exists."""
        return key in self.key_value_store

    async def set(self, key: str, value: str) -> None:
        """Set a key-value pair."""
        self.key_value_store[key] = value

    async def cleanup_old(self) -> None:
        """Remove tweets older than 7 days or excess entries if we're over capacity."""
        try:
            now = datetime.utcnow()
            cutoff = (now - timedelta(days=7)).isoformat() + "Z"

            # First remove old entries
            old_keys = [k for k, v in self.processed_tweets.items() if v < cutoff]
            for k in old_keys:
                del self.processed_tweets[k]

            # If we're still over threshold, remove oldest entries
            if len(self.processed_tweets) > self.cleanup_threshold:
                sorted_items = sorted(self.processed_tweets.items(), key=lambda x: x[1])
                excess_count = len(self.processed_tweets) - self.cleanup_threshold
                for k, _ in sorted_items[:excess_count]:
                    del self.processed_tweets[k]

            logger.info(
                f"Cleaned up {len(old_keys)} old tweets from memory. Current size: {len(self.processed_tweets)}"
            )
        except Exception as e:
            logger.error(f"Error during memory cleanup: {str(e)}", exc_info=True)


class PostgresTweetStore(TweetStore):
    """PostgreSQL implementation of tweet storage."""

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
                            CREATE TABLE IF NOT EXISTS processed_tweets (
                                tweet_id TEXT PRIMARY KEY,
                                conversation_id TEXT NOT NULL,
                                created_at TIMESTAMP WITH TIME ZONE NOT NULL,
                                processed_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
                            );
                            CREATE INDEX IF NOT EXISTS idx_conversation_id ON processed_tweets(conversation_id);
                            CREATE INDEX IF NOT EXISTS idx_created_at ON processed_tweets(created_at);

                            CREATE TABLE IF NOT EXISTS key_value_store (
                                key TEXT PRIMARY KEY,
                                value TEXT NOT NULL
                            );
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

    async def exists(self, key: str) -> bool:
        """Check if a key exists."""
        for attempt in range(self.max_retries):
            try:
                await self._ensure_connection()
                async with self.db_pool.acquire() as conn:
                    async with conn.transaction():
                        result = await conn.fetchval(
                            """
                            SELECT EXISTS(
                                SELECT 1 FROM key_value_store 
                                WHERE key = $1
                            )
                            """,
                            key,
                        )
                        return result
            except Exception as e:
                if attempt < self.max_retries - 1:
                    logger.warning(f"Database operation failed (attempt {attempt + 1}): {str(e)}")
                    await asyncio.sleep(self.connection_retry_delay)
                else:
                    logger.error("Database operation failed after retries", exc_info=True)
                    return False

    async def set(self, key: str, value: str) -> None:
        """Set a key-value pair."""
        for attempt in range(self.max_retries):
            try:
                await self._ensure_connection()
                async with self.db_pool.acquire() as conn:
                    async with conn.transaction():
                        await conn.execute(
                            """
                            INSERT INTO key_value_store (key, value)
                            VALUES ($1, $2)
                            ON CONFLICT (key) DO UPDATE SET value = EXCLUDED.value
                            """,
                            key,
                            value,
                        )
                return
            except Exception as e:
                if attempt < self.max_retries - 1:
                    logger.warning(f"Database operation failed (attempt {attempt + 1}): {str(e)}")
                    await asyncio.sleep(self.connection_retry_delay)
                else:
                    raise

    async def is_processed(self, tweet_id: str, conversation_id: str) -> bool:
        for attempt in range(self.max_retries):
            try:
                await self._ensure_connection()
                async with self.db_pool.acquire() as conn:
                    async with conn.transaction():
                        result = await conn.fetchval(
                            """
                            SELECT EXISTS(
                                SELECT 1 FROM processed_tweets 
                                WHERE tweet_id = $1 
                                OR conversation_id = $2
                            )
                        """,
                            tweet_id,
                            conversation_id,
                        )
                        return result
            except (asyncpg.PostgresConnectionError, asyncpg.CannotConnectNowError) as e:
                if attempt < self.max_retries - 1:
                    logger.warning(f"Database operation failed (attempt {attempt + 1}): {str(e)}")
                    await asyncio.sleep(self.connection_retry_delay)
                else:
                    logger.error("Database operation failed after retries", exc_info=True)
                    return False  # Safer to assume not processed
            except asyncpg.DeadlockDetectedError:
                if attempt < self.max_retries - 1:
                    await asyncio.sleep(0.1 * (attempt + 1))  # Exponential backoff
                    continue
                logger.error("Deadlock detected and max retries reached", exc_info=True)
                return False
            except Exception as e:
                logger.error(f"Error checking tweet status: {str(e)}", exc_info=True)
                return False

    async def mark_processed(self, tweet_id: str, conversation_id: str, created_at: str) -> None:
        for attempt in range(self.max_retries):
            try:
                await self._ensure_connection()
                async with self.db_pool.acquire() as conn:
                    async with conn.transaction():
                        await conn.execute(
                            """
                            INSERT INTO processed_tweets (tweet_id, conversation_id, created_at)
                            VALUES ($1, $2, $3)
                            ON CONFLICT (tweet_id) DO NOTHING
                        """,
                            tweet_id,
                            conversation_id,
                            created_at,
                        )
                return
            except (asyncpg.PostgresConnectionError, asyncpg.CannotConnectNowError) as e:
                if attempt < self.max_retries - 1:
                    logger.warning(f"Database operation failed (attempt {attempt + 1}): {str(e)}")
                    await asyncio.sleep(self.connection_retry_delay)
                else:
                    raise
            except asyncpg.DeadlockDetectedError:
                if attempt < self.max_retries - 1:
                    await asyncio.sleep(0.1 * (attempt + 1))
                    continue
                raise
            except Exception as e:
                if attempt < self.max_retries - 1:
                    logger.warning(f"Error marking tweet as processed (attempt {attempt + 1}): {str(e)}")
                    await asyncio.sleep(1)
                else:
                    raise

    async def cleanup_old(self) -> None:
        try:
            await self._ensure_connection()
            async with self.db_pool.acquire() as conn:
                async with conn.transaction():
                    # Use a more efficient deletion strategy
                    result = await conn.execute(
                        """
                        WITH old_tweets AS (
                            SELECT tweet_id
                            FROM processed_tweets
                            WHERE created_at < NOW() - INTERVAL '7 days'
                            LIMIT 10000  -- Process in batches
                        )
                        DELETE FROM processed_tweets
                        WHERE tweet_id IN (SELECT tweet_id FROM old_tweets)
                    """
                    )
                    deleted_count = result.split()[-1]
                    logger.info(f"Cleaned up {deleted_count} old tweets from database")
        except Exception as e:
            logger.error(f"Error during tweet cleanup: {str(e)}", exc_info=True)


def create_tweet_store(db_url: Optional[str] = None) -> TweetStore:
    """Factory function to create appropriate tweet store based on configuration."""
    if db_url:
        try:
            return PostgresTweetStore(db_url)
        except Exception as e:
            logger.error(f"Failed to create PostgreSQL tweet store: {str(e)}", exc_info=True)
            logger.warning("Falling back to in-memory storage")
    return InMemoryTweetStore()
