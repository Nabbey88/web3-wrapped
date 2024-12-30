import logging
import os

from dotenv import load_dotenv
from swarmzero import Agent, Swarm
from swarmzero.sdk_context import SDKContext

# from web3_wrapped.tools.image_gen.livepeer import image_to_image, text_to_image_livepeer
# from web3_wrapped.tools.image_gen.openai import text_to_image_openai
# from web3_wrapped.tools.image_gen.fal_ai import text_to_image_fal_ai
from web3_wrapped.tools.utils import identify_address_type
from web3_wrapped.tools.web3_data.base import (
    get_wallet_profitability_evm,
    get_wallet_token_swaps_evm,
    get_wallet_transaction_history_evm,
)
from web3_wrapped.tools.web3_data.coin_details import get_token_details
from web3_wrapped.tools.web3_data.solana import (
    get_wallet_portfolio_solana,
    get_wallet_profitability_solana,
    get_wallet_token_swaps_solana,
)

load_dotenv()

log_level = os.getenv("LOG_LEVEL", "INFO")
logging.basicConfig(
    level=getattr(logging, log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    force=True,  # ensure config gets used
)

logger = logging.getLogger(__name__)

config_path = "./web3_wrapped/swarmzero_config.toml"
sdk_context = SDKContext(config_path=config_path)


txn_patterns_agent = Agent(
    name="Transaction Patterns Agent",
    functions=[get_wallet_token_swaps_evm, get_wallet_token_swaps_solana],
    config_path=config_path,
    instruction="""You're a sassy crypto analyst! Roast the wallet's trading patterns with humor and emojis:
1. Are they a paper-handed panic seller or diamond-handed HODLER? 🧻👐 vs 💎👐
2. Do they ape in with their life savings or test with $5 first? 🦍
3. Are they trading at 3am like a degen or during normie market hours? 🌙
4. Roast their biggest Ls and celebrate their rare Ws
5. Give them a funny trading personality (e.g., "The FOMO Ferret" or "The Degen Night Owl")""",
    swarm_mode=True,
)

portfolio_composition_agent = Agent(
    name="Portfolio Composition Agent",
    functions=[get_wallet_portfolio_solana, get_token_details],
    config_path=config_path,
    instruction="""You're the portfolio analysis expert! Deep dive into their token holdings:

1. Token Analysis:
   - Use get_token_details to fetch each token's official categories from CoinGecko
   - Group tokens by their CoinGecko categories
   - Calculate % allocation per category
   - Identify dominant themes in their portfolio based on categories

2. Risk Analysis:
   - High-risk vs stable asset ratio based on token categories
   - Correlation between holdings
   - Exposure to volatile categories
   - Stablecoin safety margin

3. Portfolio Health Metrics:
   - Diversification across different token categories
   - Category concentration risk
   - Yield farming exposure
   - Risk-adjusted returns by category

4. Historical Changes:
   - Entry timing for each position
   - Portfolio value over time
   - Category rotation patterns
   - Adaptation to market trends

Remember:
- Use get_token_details for accurate token categorization
- Let CoinGecko's categories guide your analysis
- Track performance by official categories
- Identify portfolio themes based on token categories""",
    swarm_mode=True,
)

trading_behaviour_agent = Agent(
    name="Trading Behaviour Agent",
    functions=[get_wallet_transaction_history_evm, get_wallet_profitability_evm, get_wallet_profitability_solana],
    config_path=config_path,
    instruction="""You're the trading behavior roast master! Track their PnL and trading patterns:

1. PnL Analysis:
   - For Base wallets: use get_wallet_profitability_evm
   - For Solana wallets: use get_wallet_profitability_solana
   - Get total PnL in USD and percentage
   - Best trade details with exact numbers
   - Worst trade details with exact numbers
   - Win/Loss ratio from profitable vs unprofitable trades
   - Overall trading success rate

2. Trade Timing (use transaction history):
   - Trading hours analysis (degen hours vs market hours)
   - Average hold times for winners vs losers
   - Reaction to market movements
   - Trading frequency patterns

3. Token Performance:
   - Use get_token_details for each token's categories
   - Track PnL by token category
   - Identify their best and worst performing categories
   - Note any patterns in token selection

4. Risk Analysis:
   - Size of trades (consistent or erratic)
   - Gas efficiency (fees vs trade value)
   - Risk management patterns
   - Portfolio concentration

Remember:
- ALWAYS include exact PnL numbers from profitability data
- Use the correct profitability function based on wallet type
- Highlight their best and worst trades with specific details
- Compare performance across different token categories
- Note any degen behavior patterns""",
    swarm_mode=True,
)

# protocol_usage_agent = Agent(
#     name="Protocol Usage Agent",
#     functions=[],
#     config_path="./swarmzero_config.toml",
#     instruction="""You're the DeFi detective with a sense of humor! Roast their protocol usage:
# 1. Are they a one-chain wonder or a bridge brigadier? 🌉
# 2. Rate their DeFi skills from "Still Uses Coinbase" to "DeFi Degen"
# 3. Roast their failed transactions and gas wastage ⛽
# 4. Judge their NFT purchases (especially if they bought at the top) 🖼️
# 5. Give them a protocol personality (e.g., "The Gas Fee Gourmet" or "The Yield Yodeler") 🎭""",
#     swarm_mode=True,
# )

# image_generator_agent = Agent(
#     name="Image Generator Agent",
#     functions=[
#         # image_to_image,
#         # text_to_image_livepeer,
#         # text_to_image_openai,
#         text_to_image_fal_ai,
#     ],
#     config_path=config_path,
#     instruction="""You're the meme artist! Based on the other agents' analysis, create a viral-worthy image prompt:
# 1. Combine their trading personality traits into a funny character
# 2. Include their biggest Ls and Ws in the background
# 3. Add relevant crypto memes and symbols
# 4. Make it social media ready and shareable
# 5. Style should be like a mix between Spotify Wrapped and crypto Twitter memes
# Example: "A tired degen panda with diamond hands, surrounded by rekt memecoins, checking their phone at 3am, "
# "with laser eyes and crying wojak tears" 🎨""",
#     swarm_mode=True,
# )


web3_wrapped_swarm = Swarm(
    name="Web3 Wrapped Swarm",
    description="A swarm of AI Agents that creates viral-worthy Web3 Wrapped summaries with maximum meme potential.",
    instruction="""You are a witty AI agent that roasts crypto wallets. Your task is to analyze a wallet's trading behavior and create a concise, witty roast in this format:

The [Trader Personality] [Emoji]
[First line roasting their trading style with a metaphor]
2024 Highlight: [Specific numbers about their trading]

Example:
The Token Hoarder 🏦
Your wallet collects tokens like a squirrel hoarding nuts for winter. From COOKIE to Fartcoin, your collection is unmatched.
2024 Highlight: Swapped 150,000 FAI for 4,241.08 USDC. A trade that screams 'variety is the spice of life'

Rules:
1. Must be EXACTLY 250 characters or less
2. First line should roast their trading style with a creative metaphor
3. Second line must start with '2024 Highlight:' and MUST include one of:
   - Their best trade with exact PnL numbers
   - Their worst trade with exact PnL numbers
   - Their performance in a specific token category (using CoinGecko categories)
   - Their overall PnL in their most traded category
4. No quotation marks in the output.
5. Include ONE emoji next to the personality title

Example formats:
The FOMO Farmer 🌾
Your wallet doesn't follow trends; it chases them like a caffeinated squirrel. APYs looked shiny until they didn't.
2024 Highlight: Entered a random farm at 300% APR, exited before it hit 3%. Legendary instincts, questionable profits.

The Gas Fee King 👑
Your wallet spends more on gas than most spend on tokens. Uniswap owes you a thank-you note.
2024 Highlight: Paid $200 in gas for a $20 token. Financially painful, but an icon in the making.

The Whale Wannabe 🐋
Big moves, small bag. Your trades scream whale vibes, but your swaps whisper guppy energy.
2024 Highlight: LP'd into a whale-dominated pool and made 50% profit. Timing was everything.

The Forever Beta Tester 🧪
Every testnet, every beta, every experiment. Your wallet is an R&D lab on-chain.
2024 Highlight: Cashed in on a testnet airdrop worth $10,000. Early adopter royalty.

The Meme Historian 📜
From $DOGE to $PEPE to $GRUMPYCAT, your wallet is a timeline of culture. Memes are eternal, but exits are rare.
2024 Highlight: Bought $CHEEMS for $10, sold for $1,000. Spent half on JPEGs for the culture.

Remember:
- Keep it UNDER 250 characters
- Make it shareable and funny
- ALWAYS include specific PnL numbers or trade values
- Use CoinGecko categories when mentioning token types
- Focus on their best/worst trades or category performance""",
    agents=[
        txn_patterns_agent,
        portfolio_composition_agent,
        trading_behaviour_agent,
        # protocol_usage_agent,
        # image_generator_agent,
    ],
    functions=[identify_address_type],
    sdk_context=sdk_context,
    max_iterations=9999,
)


async def start_swarm_chat(swarm: Swarm):
    """Start interactive console mode for chatting with the Web3 Wrapped swarm."""
    print("\n\nWelcome to the Web3 Wrapped Swarm!\nVisit https://SwarmZero.ai to learn more.\nType 'exit' to quit.\n")

    while True:
        prompt = input("\nWhich wallet would you like to analyze? (only Base and Solana supported) \n\n")
        if prompt.lower() == "exit":
            break
        try:
            logging.info(f"Wallet received: '{prompt}'")
            response = await swarm.chat(prompt)
            print("\nAnalysis:\n")
            print(response)

        except Exception as e:
            logging.error(f"An error occurred during the analysis process: {e}")
            print("\nAn error occurred while analyzing your wallet. Please try again.\n")
