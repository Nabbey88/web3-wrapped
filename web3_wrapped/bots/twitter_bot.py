import asyncio
import datetime
import logging
import os
import re
import tempfile
import time
from typing import Optional
from urllib.parse import urlparse

import asyncpg
import requests
import tweepy
from swarmzero import Swarm

from .tweet_store import create_tweet_store

logger = logging.getLogger(__name__)


class TwitterBotError(Exception):
    """Base exception for Twitter bot errors."""

    pass


class ConfigurationError(TwitterBotError):
    """Raised when there's an issue with bot configuration."""

    pass


class Web3WrappedTwitterBot:
    def __init__(self, swarm: Swarm):
        logger.info("Initializing Web3 Wrapped Twitter bot...")

        # Set bot start time
        self.start_time = time.time()
        logger.info(f"Bot start time set to: {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(self.start_time))}")

        # Initialize tweet store
        db_url = os.environ.get("SWARMZERO_DATABASE_URL")
        self.tweet_store = create_tweet_store(db_url)

        # Get Twitter API credentials from environment
        # OAuth 1.0a credentials (required for all tiers)
        self.api_key = os.environ.get("TWITTER_API_KEY")
        self.api_secret = os.environ.get("TWITTER_API_SECRET")
        self.access_token = os.environ.get("TWITTER_ACCESS_TOKEN")
        self.access_token_secret = os.environ.get("TWITTER_ACCESS_TOKEN_SECRET")

        # OAuth 2.0 credentials (required for Pro tier)
        self.client_id = os.environ.get("TWITTER_CLIENT_ID")
        self.client_secret = os.environ.get("TWITTER_CLIENT_SECRET")
        self.bearer_token = os.environ.get("TWITTER_BEARER_TOKEN")

        # Validate required OAuth 1.0a credentials
        missing_creds = []
        for cred_name, cred_value in [
            ("TWITTER_API_KEY", self.api_key),
            ("TWITTER_API_SECRET", self.api_secret),
            ("TWITTER_ACCESS_TOKEN", self.access_token),
            ("TWITTER_ACCESS_TOKEN_SECRET", self.access_token_secret),
            ("TWITTER_BEARER_TOKEN", self.bearer_token),  # Bearer token is required for v2 endpoints
        ]:
            if not cred_value:
                missing_creds.append(cred_name)

        if missing_creds:
            raise ConfigurationError(f"Missing required credentials: {', '.join(missing_creds)}")

        # Check for Pro tier credentials if streaming is enabled
        if os.environ.get("TWITTER_ENABLE_STREAMING", "false").lower() == "true":
            missing_pro_creds = []
            for cred_name, cred_value in [
                ("TWITTER_CLIENT_ID", self.client_id),
                ("TWITTER_CLIENT_SECRET", self.client_secret),
            ]:
                if not cred_value:
                    missing_pro_creds.append(cred_name)

            if missing_pro_creds:
                logger.warning(
                    f"Missing Pro tier credentials: {', '.join(missing_pro_creds)}. "
                    "Streaming mode will not be available."
                )

        try:
            # Debug log credentials (masked)
            logger.debug("Credentials check:")
            logger.debug(f"API Key: {self.api_key[:4]}...{self.api_key[-4:]}")
            logger.debug(f"API Secret: {self.api_secret[:4]}...{self.api_secret[-4:]}")
            logger.debug(f"Access Token: {self.access_token[:4]}...{self.access_token[-4:]}")
            logger.debug(f"Access Token Secret: {self.access_token_secret[:4]}...{self.access_token_secret[-4:]}")

            # Initialize v2 client with OAuth 1.0a auth and bearer token
            self.client = tweepy.Client(
                consumer_key=self.api_key,
                consumer_secret=self.api_secret,
                access_token=self.access_token,
                access_token_secret=self.access_token_secret,
                bearer_token=self.bearer_token,  # Add bearer token for search endpoints
                return_type=dict,  # Ensure we get raw response data
            )
            logger.info("Twitter v2 API client initialized successfully")

            # Test the client with a get_me request
            try:
                me = self.client.get_me()
                self.my_id = me["data"]["id"]
                logger.info(f"Bot user ID: {self.my_id}")

                # Check access level from response headers
                if hasattr(me, "_headers"):
                    access_level = me._headers.get("x-access-level", "unknown")
                    logger.info(f"App access level: {access_level}")
                    if "write" not in access_level:
                        logger.warning(
                            "App does not have write access. "
                            "Please check your app permissions in the Twitter Developer Portal."
                        )

            except Exception as e:
                logger.error(f"Failed to get user info: {str(e)}", exc_info=True)
                raise ConfigurationError("Failed to verify Twitter credentials")

        except Exception as e:
            logger.error("Failed to initialize Twitter API clients", exc_info=True)
            raise ConfigurationError(f"Failed to initialize Twitter API clients: {str(e)}")

        # Store swarm instance
        self.swarm = swarm

    def extract_wallet_address(self, tweet_text: str) -> Optional[str]:
        """Extract wallet address from tweet text."""
        # Simple regex for Base and Solana addresses
        eth_pattern = r"0x[a-fA-F0-9]{40}"
        sol_pattern = r"[1-9A-HJ-NP-Za-km-z]{32,44}"

        eth_match = re.search(eth_pattern, tweet_text)
        if eth_match:
            logger.debug(f"Found Base address: {eth_match.group(0)}")
            return eth_match.group(0)

        sol_match = re.search(sol_pattern, tweet_text)
        if sol_match:
            logger.debug(f"Found Solana address: {sol_match.group(0)}")
            return sol_match.group(0)

        logger.debug("No wallet address found in tweet text")
        return None

    def _extract_image_url(self, text: str) -> tuple[Optional[str], str]:
        """Extract image URL from text and return tuple of (url, text_without_url)."""
        url_pattern = r'https?://[^\s<>"]+|www\.[^\s<>"]+'
        match = re.search(url_pattern, text)
        if not match:
            logger.debug("No image URL found in text")
            return None, text

        url = match.group(0)
        text_without_url = text.replace(url, "").strip()
        logger.debug(f"Found image URL: {url}")
        return url, text_without_url

    def _download_image(self, url: str) -> Optional[str]:
        """Download image from URL and return path to temporary file."""
        try:
            logger.info(f"Downloading image from {url}")
            response = requests.get(url, stream=True, timeout=10)
            response.raise_for_status()

            path = urlparse(url).path
            ext = os.path.splitext(path)[1] or ".png"

            temp = tempfile.NamedTemporaryFile(suffix=ext, delete=False)
            for chunk in response.iter_content(chunk_size=8192):
                temp.write(chunk)
            temp.close()
            logger.info(f"Image downloaded successfully to {temp.name}")
            return temp.name
        except requests.RequestException as e:
            logger.error(f"Failed to download image: {str(e)}", exc_info=True)
            return None
        except Exception as e:
            logger.error(f"Unexpected error downloading image: {str(e)}", exc_info=True)
            return None

    async def process_mention(self, tweet):
        """Process a mention and generate a Web3 Wrapped response."""
        # Skip tweets from before bot start
        try:
            # Parse created_at string to timestamp
            created_at = datetime.datetime.fromisoformat(tweet.created_at.replace("Z", "+00:00"))
            tweet_time = created_at.timestamp()
        except (AttributeError, ValueError):
            tweet_time = 0

        if tweet_time < self.start_time:
            logger.debug(f"Skipping tweet {tweet.id} from before bot start")
            return

        # Skip our own tweets
        if tweet.author_id == self.my_id:
            logger.debug(f"Skipping our own tweet {tweet.id}")
            return

        logger.info(f"Processing mention from tweet ID: {tweet.id}")

        try:
            wallet_address = self.extract_wallet_address(tweet.text)
            if not wallet_address:
                # logger.info("No wallet address found in tweet")
                # logger.info("Making API request (create_tweet - no wallet)")
                # response = self.client.create_tweet(
                #     text="Please include a valid Base or Solana wallet address in your request! 🦊",
                #     in_reply_to_tweet_id=tweet.id,
                # )
                # logger.info(f"Posted tweet: {response['data']['id']}")
                logger.info("No wallet address found in tweet, skipping response to save API calls.")
                return

            logger.info(f"Analyzing wallet: {wallet_address}")
            analysis = await self.swarm.chat(
                prompt=wallet_address,
                user_id=str(tweet.author_id),
                session_id=str(tweet.id),
            )
            logger.debug(f"Analysis received: {analysis[:100]}...")

            # Take first 280 characters only
            response_text = analysis[:280]
            logger.info("Making API request (create_tweet - analysis response)")
            try:
                response = self.client.create_tweet(
                    text=response_text,
                    in_reply_to_tweet_id=tweet.id,
                )
                logger.info(f"Posted tweet: {response['data']['id']}")
            except Exception as e:
                logger.error(f"Detailed error creating tweet: {str(e)}", exc_info=True)
                raise

        except tweepy.TweepyException as e:
            logger.error(f"Twitter API error: {str(e)}", exc_info=True)
            try:
                logger.info("Making API request (create_tweet - API error message)")
                self.client.create_tweet(
                    text="Sorry, something went wrong with Twitter's API. Please try again later! 🔧",
                    in_reply_to_tweet_id=tweet.id,
                )
            except tweepy.TweepyException:
                logger.error("Failed to send error message to user", exc_info=True)
        except Exception as e:
            logger.error(f"Unexpected error processing mention: {str(e)}", exc_info=True)
            try:
                logger.info("Making API request (create_tweet - general error message)")
                self.client.create_tweet(
                    text="Sorry, something went wrong while processing your request. Please try again later! 🔧",
                    in_reply_to_tweet_id=tweet.id,
                )
            except tweepy.TweepyException:
                logger.error("Failed to send error message to user", exc_info=True)

    async def _init_db(self):
        """Initialize database connection and create table if needed."""
        logger.info("Initializing database connection...")
        retries = 5
        retry_delay = 5  # seconds

        for attempt in range(retries):
            try:
                self.db_pool = await asyncpg.create_pool(
                    self.db_url,
                    min_size=2,
                    max_size=10,
                    command_timeout=60,
                    max_inactive_connection_lifetime=300,
                )

                # Create table if it doesn't exist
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
                    logger.error("Failed to connect to database after multiple attempts", exc_info=True)
                    raise
            except Exception as e:
                logger.error(f"Database initialization failed: {str(e)}", exc_info=True)
                raise

    async def _is_tweet_processed(self, tweet_id: str, conversation_id: str) -> bool:
        """Check if a tweet or its conversation has been processed."""
        try:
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
        except Exception as e:
            logger.error(f"Error checking tweet status: {str(e)}", exc_info=True)
            # If we can't check the status, assume it's not processed
            # This is safer than skipping potentially unprocessed tweets
            return False

    async def _mark_tweet_processed(self, tweet_id: str, conversation_id: str, created_at: str):
        """Mark a tweet as processed in the database."""
        retries = 3
        for attempt in range(retries):
            try:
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
            except Exception as e:
                if attempt < retries - 1:
                    logger.warning(f"Error marking tweet as processed (attempt {attempt + 1}): {str(e)}")
                    await asyncio.sleep(1)
                else:
                    logger.error("Failed to mark tweet as processed after multiple attempts", exc_info=True)
                    raise

    async def _cleanup_old_tweets(self):
        """Remove tweets older than 7 days from the database."""
        try:
            async with self.db_pool.acquire() as conn:
                async with conn.transaction():
                    result = await conn.execute(
                        """
                        DELETE FROM processed_tweets
                        WHERE created_at < NOW() - INTERVAL '7 days'
                        """
                    )
                    deleted_count = result.split()[-1]  # Extract number from "DELETE X" message
                    logger.info(f"Cleaned up {deleted_count} old tweets from database")
        except Exception as e:
            logger.error(f"Error during tweet cleanup: {str(e)}", exc_info=True)
            # Don't raise the error - cleanup failure shouldn't stop the bot

    async def start(self):
        """Start the Twitter bot."""
        logger.info("Starting Web3 Wrapped Twitter bot...")

        try:
            # Initialize tweet store
            await self.tweet_store.initialize()

            bot_username = os.getenv("TWITTER_BOT_USERNAME")
            if not bot_username:
                raise ConfigurationError("Missing TWITTER_BOT_USERNAME in .env file")
            logger.info(f"Bot username: @{bot_username}")

            # Check if streaming mode is enabled (requires Pro tier)
            enable_streaming = os.getenv("TWITTER_ENABLE_STREAMING", "false").lower() == "true"

            if enable_streaming:
                try:
                    logger.info("Streaming mode enabled, attempting to start streaming...")
                    await self._start_streaming(bot_username)
                except tweepy.errors.Forbidden as e:
                    logger.warning(f"Streaming mode failed (requires Pro tier): {str(e)}")
                    logger.info("Falling back to polling mode...")
                    await self._start_polling(bot_username)
            else:
                logger.info("Streaming mode disabled, using polling mode...")
                await self._start_polling(bot_username)

        except Exception as e:
            logger.error(f"Failed to start bot: {str(e)}", exc_info=True)
            raise

    async def _start_streaming(self, bot_username: str):
        """Start the bot in streaming mode (requires Elevated access)."""
        logger.info("Initializing streaming mode...")

        class MentionStream(tweepy.StreamingClient):
            def __init__(self, bearer_token, bot):
                super().__init__(bearer_token, wait_on_rate_limit=True)
                self.bot = bot
                self.reconnect_attempt = 0
                self.max_reconnect_attempts = 5
                self.reconnect_delay = 5  # Initial delay in seconds

            async def on_tweet(self, tweet):
                try:
                    if tweet.author_id != self.bot.my_id:  # Use stored bot ID
                        logger.info(f"Received mention from user {tweet.author_id}")
                        await self.bot.process_mention(tweet)
                except Exception as e:
                    logger.error(f"Error processing streamed tweet: {str(e)}", exc_info=True)

            def on_error(self, status):
                logger.error(f"Stream error: {status}")
                self._handle_error()

            def on_connection_error(self):
                logger.error("Stream connection error")
                self._handle_error()

            def on_disconnect(self):
                logger.warning("Stream disconnected")
                self._handle_error()

            def _handle_error(self):
                if self.reconnect_attempt < self.max_reconnect_attempts:
                    self.reconnect_attempt += 1
                    delay = min(
                        300, self.reconnect_delay * (2 ** (self.reconnect_attempt - 1))
                    )  # Exponential backoff, max 5 minutes
                    logger.info(
                        "Attempting to reconnect in %d seconds (attempt %d/%d)",
                        delay,
                        self.reconnect_attempt,
                        self.max_reconnect_attempts,
                    )
                    time.sleep(delay)
                    try:
                        self.filter(tweet_fields=["author_id", "conversation_id", "created_at"])
                        self.reconnect_attempt = 0  # Reset on successful reconnection
                        logger.info("Successfully reconnected to stream")
                    except Exception as e:
                        logger.error(f"Failed to reconnect: {str(e)}", exc_info=True)
                else:
                    logger.error("Max reconnection attempts reached, falling back to polling mode")
                    asyncio.create_task(self.bot._start_polling(bot_username))

        while True:
            try:
                stream = MentionStream(self.bearer_token, self)
                logger.info(f"Setting up stream rule for @{bot_username}")

                # Clean up existing rules
                rules = stream.get_rules()
                if rules.data:
                    rule_ids = [rule.id for rule in rules.data]
                    stream.delete_rules(rule_ids)

                # Add new rule
                stream.add_rules(tweepy.StreamRule(f"@{bot_username}"))
                logger.info("Starting stream filter...")

                stream.filter(tweet_fields=["author_id", "conversation_id", "created_at"])
            except Exception as e:
                logger.error(f"Stream initialization failed: {str(e)}", exc_info=True)
                logger.info("Falling back to polling mode...")
                await self._start_polling(bot_username)
                break

    async def _start_polling(self, bot_username: str):
        """Start the bot in polling mode (works with free/basic tier access)."""
        logger.info("Starting polling for mentions...")

        # Store start time in ISO format for comparison
        start_time_iso = datetime.datetime.fromtimestamp(self.start_time).isoformat() + "Z"
        logger.info(f"Bot start time (ISO): {start_time_iso}")

        # Rate limit constants (requests per 15 minutes)
        SEARCH_TWEETS_LIMIT = 60  # Basic tier limit for /2/tweets/search/recent
        FIFTEEN_MINUTES = 900  # in seconds

        # Calculate safe polling interval based on search endpoint limit
        requests_per_window = SEARCH_TWEETS_LIMIT

        # Calculate interval with 20% safety buffer
        POLLING_INTERVAL = int((FIFTEEN_MINUTES / requests_per_window) * 1.2)
        logger.info(f"Setting polling interval to {POLLING_INTERVAL} seconds based on rate limits")

        cleanup_counter = 0
        while True:
            try:
                logger.debug("Checking for new mentions...")
                # Use v2 search endpoint to find mentions
                query = f"@{bot_username}"  # Simplified query to catch all mentions
                logger.info("Making API request (search_recent_tweets)")
                mentions = self.client.search_recent_tweets(
                    query=query,
                    tweet_fields=["created_at", "text", "author_id", "conversation_id"],
                    expansions=["author_id", "referenced_tweets.id"],
                    max_results=10,  # Minimum allowed value
                    start_time=(
                        datetime.datetime.fromtimestamp(self.start_time) - datetime.timedelta(seconds=10)
                    ).isoformat()
                    + "Z",
                )

                if mentions.get("data"):
                    logger.info(f"Found {len(mentions['data'])} mentions")
                    # Process mentions in reverse order (oldest first)
                    for tweet_data in sorted(mentions["data"], key=lambda t: t["created_at"]):
                        tweet_id = tweet_data["id"]
                        created_at = tweet_data["created_at"]
                        conversation_id = tweet_data.get("conversation_id", tweet_id)

                        # Skip tweets created before bot start time
                        if created_at < start_time_iso:
                            logger.debug(f"Skipping tweet {tweet_id} from before bot start time")
                            continue

                        # Check if tweet or conversation already processed
                        if await self.tweet_store.is_processed(tweet_id, conversation_id):
                            logger.debug(f"Skipping already processed tweet/conversation: {tweet_id}")
                            continue

                        if tweet_data["author_id"] != self.my_id:
                            logger.info(f"Processing new mention: {tweet_id}")
                            logger.debug(f"Tweet text: {tweet_data['text']}")

                            # Convert dict to object for compatibility with process_mention
                            tweet = type("Tweet", (), tweet_data)
                            await self.process_mention(tweet)

                            # Mark as processed after successful processing
                            created_at = datetime.datetime.fromisoformat(created_at.replace("Z", "+00:00"))
                            # Convert created_at to datetime object
                            if isinstance(created_at, str):
                                created_at = datetime.datetime.fromisoformat(created_at.replace("Z", "+00:00"))
                            await self.tweet_store.mark_processed(tweet_id, conversation_id, created_at)
                else:
                    logger.debug("No mentions found in this poll")

                # Cleanup old tweets periodically (every 100 polls)
                cleanup_counter += 1
                if cleanup_counter >= 100:
                    logger.info("Running periodic cleanup of old tweets")
                    await self.tweet_store.cleanup_old()
                    cleanup_counter = 0

                logger.debug(f"Waiting {POLLING_INTERVAL} seconds until next poll...")
                await asyncio.sleep(POLLING_INTERVAL)

            except tweepy.errors.TooManyRequests as e:
                # Get reset time from headers if available
                reset_time = None
                if hasattr(e, "response") and e.response is not None:
                    reset_time = e.response.headers.get("x-rate-limit-reset")

                if reset_time:
                    wait_time = int(reset_time) - int(time.time())
                    wait_time = max(wait_time, 0)  # Ensure non-negative
                    minutes = wait_time // 60
                    seconds = wait_time % 60
                    logger.warning(f"Rate limit reached, waiting {minutes}m {seconds}s until reset...")
                else:
                    wait_time = FIFTEEN_MINUTES
                    logger.warning("Rate limit reached, waiting 15 minutes before retry...")

                await asyncio.sleep(wait_time)
                continue

            except tweepy.errors.Forbidden:
                logger.error("Authentication error", exc_info=True)
                raise ConfigurationError(
                    "Twitter API authentication failed. "
                    "Please check your credentials and ensure your app is properly set up in a project."
                )

            except Exception as e:
                logger.error(f"Error during polling: {str(e)}", exc_info=True)
                await asyncio.sleep(300)  # Wait 5 minutes after error
                continue
