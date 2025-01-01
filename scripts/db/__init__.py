import json
import logging
import os
from typing import Optional

import asyncpg
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
log_level = os.getenv("LOG_LEVEL", "INFO")
logging.basicConfig(
    level=getattr(logging, log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


class CoinDatabase:
    def __init__(self):
        self.db_url = os.getenv("SWARMZERO_DATABASE_URL")
        self.pool = None
        self._initialized = False

    async def initialize(self) -> bool:
        """Initialize database connection pool and create table if needed.
        Returns True if successful, False if database is not available."""
        if self._initialized:
            return True

        if not self.db_url:
            logger.warning("SWARMZERO_DATABASE_URL not set, will use file-based lookup")
            return False

        try:
            logger.info("Initializing database connection pool")
            self.pool = await asyncpg.create_pool(
                self.db_url,
                min_size=2,
                max_size=10,
            )

            # Create table if it doesn't exist
            async with self.pool.acquire() as conn:
                await conn.execute(
                    """
                    CREATE TABLE IF NOT EXISTS coin_dictionary (
                        token_name TEXT PRIMARY KEY,
                        coingecko_id TEXT NOT NULL,
                        created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
                        updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
                    );
                    CREATE INDEX IF NOT EXISTS idx_coingecko_id ON coin_dictionary(coingecko_id);
                    """
                )
            logger.info("Database initialization complete")
            self._initialized = True
            return True

        except Exception as e:
            logger.error(f"Failed to initialize database: {str(e)}")
            return False

    async def get_coin_id(self, token_name: str) -> Optional[str]:
        """Get CoinGecko ID for a token name. Returns None if not found."""
        if not self._initialized:
            return None

        try:
            async with self.pool.acquire() as conn:
                record = await conn.fetchrow(
                    "SELECT coingecko_id FROM coin_dictionary WHERE token_name = $1",
                    token_name.lower(),  # Case-insensitive lookup
                )
                return record["coingecko_id"] if record else None
        except Exception as e:
            logger.error(f"Error looking up coin ID: {str(e)}")
            return None

    async def add_coin(self, token_name: str, coingecko_id: str) -> bool:
        """Add or update a coin mapping. Returns True if successful."""
        if not self._initialized:
            return False

        try:
            async with self.pool.acquire() as conn:
                await conn.execute(
                    """
                    INSERT INTO coin_dictionary (token_name, coingecko_id)
                    VALUES ($1, $2)
                    ON CONFLICT (token_name) 
                    DO UPDATE SET 
                        coingecko_id = $2,
                        updated_at = CURRENT_TIMESTAMP
                    """,
                    token_name.lower(),
                    coingecko_id,
                )
                return True
        except Exception as e:
            logger.error(f"Error adding coin: {str(e)}")
            return False

    async def migrate_from_json(self, json_path: str) -> bool:
        """Migrate data from JSON file to database. Returns True if successful."""
        if not self._initialized:
            return False

        try:
            with open(json_path, "r") as f:
                coin_dict = json.load(f)

            logger.info(f"Starting migration of {len(coin_dict)} coins from {json_path}")

            async with self.pool.acquire() as conn:
                # Process in batches of 1000
                batch_size = 1000
                entries = list(coin_dict.items())
                for i in range(0, len(entries), batch_size):
                    batch = entries[i : i + batch_size]
                    await conn.executemany(
                        """
                        INSERT INTO coin_dictionary (token_name, coingecko_id) 
                        VALUES ($1, $2) 
                        ON CONFLICT (token_name) DO NOTHING
                        """,
                        [(name.lower(), id_) for name, id_ in batch],
                    )
                    logger.info(f"Processed {min(i + batch_size, len(entries))} of {len(entries)} entries")

            logger.info("Migration completed successfully")
            return True

        except Exception as e:
            logger.error(f"Error during migration: {str(e)}")
            return False


# Global instance
coin_db = CoinDatabase()
