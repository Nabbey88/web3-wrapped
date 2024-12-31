# Web3 Wrapped

AI Agent that analyzes on-chain activity and delivers personalized insights through both an interactive console and Twitter bot. Get your Web3 Wrapped analysis by running the tool directly or by tweeting your wallet address to the bot.

## Overview

Web3 Wrapped is an AI-powered analytics tool that provides personalized insights into users' crypto trading activities with a fun, meme-worthy twist. Similar to Spotify Wrapped, it analyzes on-chain data to create shareable summaries of trading patterns, portfolio composition, and behavior - all delivered with humor and crypto culture references. Available as both an interactive tool and an automated Twitter bot.

## Features

- **Multi-Chain Support**: Currently supports Base (EVM) and Solana chains
- **Transaction Pattern Analysis**: Evaluates trading timing, frequency, and style
- **Portfolio Composition Review**: Analyzes token holdings and investment choices
- **Trading Behavior Assessment**: Examines trade performance and decision patterns
- **PnL Tracking**: Tracks best/worst trades and overall profitability across chains
- **Token Categorization**: Uses CoinGecko categories for deeper token analysis
- **Shareable Results**: Text-based analysis formatted for Twitter (under 280 characters)
- **Twitter Bot Mode**: Responds to mentions with wallet analyses (Basic tier compatible)

## Usage Modes

### Interactive Console
Run the application in interactive mode to analyze wallets directly:
```bash
poetry run python main.py
```

### Twitter Bot
Run as a Twitter bot that responds to mentions with wallet analyses:
```bash
poetry run python main.py --twitter-bot
```
The bot will monitor mentions and automatically analyze any wallet addresses included in tweets.

## Architecture

The project uses a swarm of specialized AI agents:

- **Transaction Patterns Agent**: Analyzes trading patterns and timing
- **Portfolio Composition Agent**: Reviews token holdings and investment choices using CoinGecko categories
- **Trading Behavior Agent**: Evaluates trading decisions and PnL performance
- **Image Generator Agent**: Creates custom memes using fal.ai

## Environment Variables
```
# Moralis API (for Base and Solana data)
MORALIS_API_KEY=your_moralis_key
MORALIS_BASE_URL=https://deep-index.moralis.io/api/v2.2
MORALIS_SOLANA_URL=https://solana-gateway.moralis.io

# Token Data
COINGECKO_API_KEY=your_coingecko_key

# Solana PnL Tracking
SOLANA_TRACKER_API_KEY=your_solana_tracker_key
SOLANA_TRACKER_API_URL=https://data.solanatracker.io

# Image Generation
LIVEPEER_API_KEY=your_livepeer_key
LIVEPEER_API_URL=https://dream-gateway.livepeer.cloud
OPENAI_API_KEY=your_openai_key
FAL_KEY=your_fal_key

# Twitter Bot
TWITTER_API_KEY=your_api_key_here
TWITTER_API_SECRET=your_api_secret_here
TWITTER_ACCESS_TOKEN=your_access_token_here
TWITTER_ACCESS_TOKEN_SECRET=your_access_token_secret_here
TWITTER_BEARER_TOKEN=your_bearer_token_here
TWITTER_BOT_USERNAME=YourBotUsername

# Logging
LOG_LEVEL=INFO # Optional, defaults to INFO
SWARMZERO_LOG_LEVEL=INFO
```

## Setup

1. Clone the repository
2. Install Poetry if you haven't already:
```bash
curl -sSL https://install.python-poetry.org | python3 -
``` 
3. Install dependencies:
```bash
poetry install
```
4. Copy `.env.example` to `.env` and fill in your API keys
5. Run the application in your preferred mode:
   - Interactive console: `poetry run python main.py`
   - Twitter bot: `poetry run python main.py --twitter-bot`

## Twitter Bot Setup

1. Create a Twitter Developer Account and Project
2. Enable OAuth 1.0a in your app settings
3. Generate the following credentials and add them to `.env`:
   - API Key and Secret
   - Access Token and Secret
   - Bearer Token
4. Set your bot's username in `TWITTER_BOT_USERNAME`
5. Ensure your app has "Read and Write" permissions

### Twitter Bot Operation
The bot operates in polling mode by default, compatible with Twitter's Basic (free) tier:

- **Polling Interval**: Checks for new mentions every ~15-18 seconds (adjusted for rate limits)
- **Rate Limits**: 
  - Respects Twitter's Basic tier limits (60 requests per 15 minutes)
  - Search requests must have start_time at least 10 seconds in the past
- **Mention Processing**:
  - Monitors mentions of its username
  - Extracts Base (EVM) or Solana wallet addresses from tweets
  - Generates and posts Web3 Wrapped analysis as a reply
  - Skips mentions older than its start time
  - Avoids processing its own tweets
- **Error Handling**:
  - Automatically handles rate limits with appropriate waiting periods
  - Provides user-friendly error messages for common issues
  - Retries after temporary failures
  - Logs detailed error information for debugging

### Response Format
- Text-only replies (280 characters max)
- Includes key insights about wallet activity
- Automatically formats analysis for Twitter's character limit

### Optional Pro Tier Features
If you have Twitter API Pro tier access, you can enable streaming mode:
1. Set `TWITTER_ENABLE_STREAMING=true` in your `.env`
2. Add Pro tier credentials:
   - Client ID
   - Client Secret

The bot will automatically fall back to polling mode if streaming is unavailable.

## Development

The project is structured into modules:
- `web3_wrapped/tools/web3_data/`: On-chain data fetching and analysis
  - `base.py`: Base (EVM) chain data and PnL tracking
  - `solana.py`: Solana chain data and PnL tracking
  - `coin_details.py`: Token categorization using CoinGecko
- `web3_wrapped/tools/image_gen/`: AI image generation services
- `web3_wrapped/tools/utils/`: Shared utilities and helpers
- `web3_wrapped/bots/`: Twitter bot implementation

## Deployment Guide
### Render.com
- Create a new project
- Deploy new Postgres database
  - Copy the *Internal Database URL* and use it as the value for `SWARMZERO_DATABASE_URL`
    - [NOTE] You **must** change the scheme from `postgresql` to `postgresql+asyncpg`
- Deploy a new **background worker** for the twitter bot
  - Connect the repo
  - Run command: `poetry run python main.py --twitter-bot`
  - Add all the environment variables (including the new database URL)
