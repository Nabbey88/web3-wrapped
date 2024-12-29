# Web3 Wrapped

AI Agent that gives crypto users details about their on-chain activity and proposes actions to them for profitability.
## Overview

Web3 Wrapped is an AI-powered analytics tool that provides personalized insights into users' crypto trading activities with a fun, meme-worthy twist. Similar to Spotify Wrapped, it analyzes on-chain data to create shareable summaries of trading patterns, portfolio composition, and behavior - all delivered with humor and crypto culture references.

## Features

- **Multi-Chain Support**: Currently supports Base (EVM) and Solana chains
- **Transaction Pattern Analysis**: Evaluates trading timing, frequency, and style
- **Portfolio Composition Review**: Analyzes token holdings and investment choices
- **Trading Behavior Assessment**: Examines trade performance and decision patterns
- **AI-Generated Meme Images**: Creates custom memes based on user's trading personality
- **Shareable Results**: Formatted for easy sharing on social media

## Architecture

The project uses a swarm of specialized AI agents:

- **Transaction Patterns Agent**: Analyzes trading patterns and timing
- **Portfolio Composition Agent**: Reviews token holdings and investment choices
- **Trading Behavior Agent**: Evaluates trading decisions and performance
- **Image Generator Agent**: Creates custom memes using fal.ai

## Environment Variables
```
MORALIS_API_KEY=your_moralis_key
MORALIS_BASE_URL=https://deep-index.moralis.io/api/v2.2
LIVEPEER_API_KEY=your_livepeer_key
LIVEPEER_API_URL=https://dream-gateway.livepeer.cloud
OPENAI_API_KEY=your_openai_key
FAL_KEY=your_fal_key
LOG_LEVEL=INFO # Optional, defaults to INFO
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
5. Run the application from the project root:
```bash
poetry run python main.py
```
This will start the Web3 Wrapped application, allowing you to analyze your crypto trading activity and generate memes.


## Development

The project is structured into modules:
- `web3_wrapped/tools/web3_data/`: On-chain data fetching and analysis
- `web3_wrapped/tools/image_gen/`: AI image generation services
- `web3_wrapped/tools/utils/`: Shared utilities and helpers
