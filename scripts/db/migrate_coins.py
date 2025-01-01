import asyncio
import logging
import os
import sys

from scripts.db import coin_db

# Configure logging
log_level = os.getenv("LOG_LEVEL", "INFO")
logging.basicConfig(
    level=getattr(logging, log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)


async def main():
    """Migrate coin dictionary from JSON to database."""
    try:
        # Initialize database
        if not await coin_db.initialize():
            logger.error("Failed to initialize database")
            sys.exit(1)

        # Get path to JSON file - look in data directory
        project_root = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
        json_path = os.path.join(project_root, "data", "coin_dict.json")
        if not os.path.exists(json_path):
            logger.error(f"JSON file not found: {json_path}")
            sys.exit(1)

        # Migrate data
        if not await coin_db.migrate_from_json(json_path):
            logger.error("Migration failed")
            sys.exit(1)

        logger.info("Migration completed successfully")

    except Exception as e:
        logger.error(f"Migration failed: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
