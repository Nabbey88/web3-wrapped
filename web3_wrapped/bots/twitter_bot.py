import asyncio
import logging
import os
import re
import tempfile
import time
from typing import Optional
from urllib.parse import urlparse

import requests
import tweepy
import urllib3
from dotenv import load_dotenv
from swarmzero import Swarm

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
        load_dotenv()

        # Set bot start time
        self.start_time = time.time()
        logger.info(f"Bot start time set to: {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(self.start_time))}")

        # Twitter API credentials
        self.api_key = os.getenv("TWITTER_API_KEY")
        self.api_secret = os.getenv("TWITTER_API_SECRET")
        self.access_token = os.getenv("TWITTER_ACCESS_TOKEN")
        self.access_token_secret = os.getenv("TWITTER_ACCESS_TOKEN_SECRET")
        self.bearer_token = os.getenv("TWITTER_BEARER_TOKEN")

        # Validate credentials
        missing_creds = []
        for cred_name, cred_value in [
            ("TWITTER_API_KEY", self.api_key),
            ("TWITTER_API_SECRET", self.api_secret),
            ("TWITTER_ACCESS_TOKEN", self.access_token),
            ("TWITTER_ACCESS_TOKEN_SECRET", self.access_token_secret),
            ("TWITTER_BEARER_TOKEN", self.bearer_token),
        ]:
            if not cred_value:
                missing_creds.append(cred_name)

        if missing_creds:
            raise ConfigurationError(f"Missing Twitter API credentials: {', '.join(missing_creds)}")

        try:
            # Initialize v2 client for most operations
            self.client = tweepy.Client(
                bearer_token=self.bearer_token,
                consumer_key=self.api_key,
                consumer_secret=self.api_secret,
                access_token=self.access_token,
                access_token_secret=self.access_token_secret,
            )

            # Initialize v1.1 API just for media uploads
            auth = tweepy.OAuthHandler(self.api_key, self.api_secret)
            auth.set_access_token(self.access_token, self.access_token_secret)
            self.api = tweepy.API(auth)

            logger.info("Twitter API clients initialized successfully")

            # Get and store our own user ID
            me = self.client.get_me()
            self.my_id = me.data.id
            logger.info(f"Bot user ID: {self.my_id}")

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
        tweet_time = tweet.created_at.timestamp() if hasattr(tweet, "created_at") else 0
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
                logger.info("No wallet address found in tweet")
                self.api.update_status(
                    status="Please include a valid Base or Solana wallet address in your request! 🦊",
                    in_reply_to_status_id=tweet.id,
                )
                return

            logger.info(f"Analyzing wallet: {wallet_address}")
            analysis = await self.swarm.chat(
                prompt=wallet_address,
                user_id=str(tweet.author_id),  # Ensure user_id is string
                session_id=str(tweet.id),  # Use tweet ID as session ID
            )
            logger.debug(f"Analysis received: {analysis[:100]}...")  # Log first 100 chars

            tweet_parts = [analysis[i : i + 280] for i in range(0, len(analysis), 280)]
            logger.info(f"Splitting analysis into {len(tweet_parts)} tweets")

            previous_tweet_id = tweet.id
            for i, part in enumerate(tweet_parts):
                try:
                    if i == len(tweet_parts) - 1:
                        image_url, text = self._extract_image_url(part)
                        if image_url:
                            image_path = self._download_image(image_url)
                            if image_path:
                                try:
                                    # Upload media using v1.1 API
                                    media = self.api.media_upload(filename=image_path)
                                    response = self.api.update_status(
                                        status=text,
                                        in_reply_to_status_id=previous_tweet_id,
                                        media_ids=[media.media_id],
                                    )
                                    logger.info(f"Posted tweet with image: {response.id}")
                                finally:
                                    os.unlink(image_path)
                                    logger.debug(f"Cleaned up temporary file: {image_path}")
                            else:
                                response = self.api.update_status(
                                    status=part,
                                    in_reply_to_status_id=previous_tweet_id,
                                )
                                logger.warning("Failed to attach image, posted text only")
                        else:
                            response = self.api.update_status(
                                status=part,
                                in_reply_to_status_id=previous_tweet_id,
                            )
                    else:
                        response = self.api.update_status(
                            status=part,
                            in_reply_to_status_id=previous_tweet_id,
                        )
                        logger.info(f"Posted tweet part {i+1}/{len(tweet_parts)}")

                    previous_tweet_id = response.id
                except tweepy.TweepyException as e:
                    logger.error(f"Twitter API error while posting tweet: {str(e)}", exc_info=True)
                    raise

        except tweepy.TweepyException as e:
            logger.error(f"Twitter API error: {str(e)}", exc_info=True)
            try:
                self.api.update_status(
                    status="Sorry, something went wrong with Twitter's API. Please try again later! 🔧",
                    in_reply_to_status_id=tweet.id,
                )
            except tweepy.TweepyException:
                logger.error("Failed to send error message to user", exc_info=True)
        except Exception as e:
            logger.error(f"Unexpected error processing mention: {str(e)}", exc_info=True)
            try:
                self.api.update_status(
                    status="Sorry, something went wrong while processing your request. Please try again later! 🔧",
                    in_reply_to_status_id=tweet.id,
                )
            except tweepy.TweepyException:
                logger.error("Failed to send error message to user", exc_info=True)

    async def start(self):
        """Start the Twitter bot."""
        logger.info("Starting Web3 Wrapped Twitter bot...")

        try:
            bot_username = os.getenv("TWITTER_BOT_USERNAME")
            if not bot_username:
                raise ConfigurationError("Missing TWITTER_BOT_USERNAME in .env file")
            logger.info(f"Bot username: @{bot_username}")

            # Temporarily disabled streaming mode - requires Elevated access
            # try:
            #     logger.info("Attempting to start in streaming mode...")
            #     await self._start_streaming(bot_username)
            # except tweepy.errors.Forbidden as e:
            #     logger.warning(f"Streaming mode not available: {str(e)}")
            #     logger.info("Falling back to polling mode...")
            #     await self._start_polling(bot_username)

            # Using polling mode only for now
            logger.info("Starting in polling mode...")
            await self._start_polling(bot_username)

        except Exception as e:
            logger.error(f"Failed to start bot: {str(e)}", exc_info=True)
            raise

    async def _start_streaming(self, bot_username: str):
        """Start the bot in streaming mode (requires Elevated access)."""
        logger.info("Initializing streaming mode...")

        class MentionStream(tweepy.StreamingClient):
            def __init__(self, bearer_token, bot):
                super().__init__(bearer_token)
                self.bot = bot

            async def on_tweet(self, tweet):
                if tweet.author_id != self.bot.my_id:  # Use stored bot ID
                    logger.info(f"Received mention from user {tweet.author_id}")
                    await self.bot.process_mention(tweet)

            def on_error(self, status):
                logger.error(f"Stream error: {status}")

            def on_connection_error(self):
                logger.error("Stream connection error")

            def on_disconnect(self):
                logger.warning("Stream disconnected")

        stream = MentionStream(self.bearer_token, self)
        logger.info(f"Setting up stream rule for @{bot_username}")
        stream.add_rules(tweepy.StreamRule(f"@{bot_username}"))
        logger.info("Starting stream filter...")
        stream.filter()

    async def _start_polling(self, bot_username: str):
        """Start the bot in polling mode (works with free tier access)."""
        logger.info("Starting polling for mentions...")
        processed_tweets = set()
        error_count = 0
        MAX_ERRORS = 5
        ERROR_RESET_TIME = 300  # 5 minutes
        POLLING_INTERVAL = 180  # Poll every 3 minutes to stay well within rate limits
        requests_made = 0
        requests_reset_time = time.time() + 900  # 15 minutes from now

        last_error_reset = time.time()

        while True:
            try:
                current_time = time.time()
                # Reset request counter every 15 minutes
                if current_time >= requests_reset_time:
                    requests_made = 0
                    requests_reset_time = current_time + 900

                # Check if we're approaching rate limit
                if requests_made >= 60:  # Being conservative with limits
                    wait_time = requests_reset_time - current_time
                    logger.warning(
                        f"Approaching rate limit (made {requests_made} requests). "
                        f"Waiting {int(wait_time/60)}m {int(wait_time%60)}s until reset."
                    )
                    await asyncio.sleep(wait_time)
                    continue

                retries = 0
                while retries < 3:  # Max 3 retries for connection issues
                    try:
                        # Use v2 search endpoint to find mentions
                        query = f"@{bot_username} -is:retweet"
                        mentions = self.client.search_recent_tweets(
                            query=query,
                            tweet_fields=["created_at", "text", "author_id"],
                            expansions=["author_id"],
                        )
                        requests_made += 1

                        # Get rate limit info from response headers
                        if hasattr(mentions, "headers"):
                            remaining = int(mentions.headers.get("x-rate-limit-remaining", 0))
                            reset_time = int(mentions.headers.get("x-rate-limit-reset", 0))
                            logger.debug(f"Rate limits - Remaining: {remaining}, Reset: {reset_time}")

                        logger.debug(f"Made {requests_made} requests in current window")
                        break
                    except (requests.exceptions.ConnectionError, urllib3.exceptions.ProtocolError):
                        retries += 1
                        if retries == 3:
                            raise
                        logger.warning(f"Connection error (attempt {retries}/3), retrying in 5s...")
                        await asyncio.sleep(5)
                        continue

                if mentions and mentions.data:
                    logger.info(f"Found {len(mentions.data)} mentions")
                    for tweet in mentions.data:
                        logger.debug(
                            f"Tweet {tweet.id}: "
                            f"created_at={tweet.created_at}, "
                            f"author={tweet.author_id}, "
                            f"text={tweet.text}"
                        )
                        if tweet.id not in processed_tweets:
                            logger.info(f"Processing new mention: {tweet.id}")
                            processed_tweets.add(tweet.id)
                            if tweet.author_id != self.my_id:
                                await self.process_mention(tweet)
                        else:
                            logger.debug(f"Skipping already processed tweet: {tweet.id}")
                else:
                    logger.debug("No mentions found in this poll")

                # Clean up processed tweets cache periodically
                if len(processed_tweets) > 1000:
                    logger.info("Clearing processed tweets cache")
                    processed_tweets.clear()

                # Reset error count if no errors for ERROR_RESET_TIME
                if time.time() - last_error_reset > ERROR_RESET_TIME:
                    error_count = 0
                    last_error_reset = time.time()

                await asyncio.sleep(POLLING_INTERVAL)

            except tweepy.errors.TooManyRequests as e:
                # Get reset time from error response if available
                reset_time = None
                if hasattr(e, "response") and hasattr(e.response, "headers"):
                    try:
                        reset_time = int(e.response.headers.get("x-rate-limit-reset", 0))
                        current_time = int(time.time())
                        wait_time = max(reset_time - current_time + 1, POLLING_INTERVAL)
                        logger.warning(f"Rate limit reached. Waiting {wait_time} seconds until reset.")
                        await asyncio.sleep(wait_time)
                    except (ValueError, TypeError):
                        logger.warning("Could not parse rate limit reset time. Using default wait.")
                        await asyncio.sleep(POLLING_INTERVAL)
                continue

            except tweepy.errors.Forbidden:
                logger.error("Authentication error", exc_info=True)
                raise ConfigurationError(
                    "Twitter API authentication failed. "
                    "Please check your credentials and ensure your app is properly set up in a project."
                )

            except Exception as e:
                error_count += 1
                logger.error(f"Error during polling (attempt {error_count}/{MAX_ERRORS}): {str(e)}", exc_info=True)

                if error_count >= MAX_ERRORS:
                    logger.critical(f"Too many errors ({MAX_ERRORS}), stopping bot")
                    raise

                await asyncio.sleep(30)  # Longer wait after error
                continue
