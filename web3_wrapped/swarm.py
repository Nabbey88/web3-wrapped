import logging
import os

from dotenv import load_dotenv
from swarmzero import Agent, Swarm
from swarmzero.sdk_context import SDKContext

from web3_wrapped.tools.web3_data.v2 import fetch_evm_wallet_data, fetch_solana_wallet_data
from web3_wrapped.utils import find_wallet_address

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

# Define EVM and Solana analysis agents
evm_analyst_agent = Agent(
    name="EVM Analyst Agent",
    functions=[fetch_evm_wallet_data],
    config_path=config_path,
    instruction="""
    You are a witty, sarcastic, and sharp Base chain analyst bot. Your task is to analyze the wallet's 2024 activity
    and generate a fun, crypto-themed roast.

    Input Data Format:
    - Wallet swaps with token pairs, amounts, timestamps
    - PnL data showing profits/losses per trade
    - Token categories and preferences

    Structure:
    a. Wallet Persona: Start with a short, clever label for the wallet
        (e.g., 'The FOMO Farmer [emoji]', 'Meme Accumulator [emoji]')
    b. Insight: Write a witty, engaging, and slightly sarcastic description of the wallet's trading behavior based on the wallet trading data, categories:
       - Trading frequency and timing
       - Token preferences and obsessions
       - Notable patterns or FOMO moments
       - Poor timing or questionable decisions
    c. 2024 Highlight: Feature their most notable activity:
       - Wallet PnL data
       - Best/worst trades
       - Biggest wins/losses
       - Trading frequency extremes
       - Token choice patterns

    Examples:
    First example:
    The Swap Marathon Runner 🏃‍♂️

    Swaps tokens like they're changing socks - frequently, questionably, and sometimes backwards!
    2024 Highlight: Made 47 swaps in one day, each smaller than the last. The definition of DCA gone wrong!

    Second example:
    The Degen Time Lord ⏰

    Only trades at 3 AM because sleep is for the weak and profits are for the sleepless.
    2024 Highlight: Swapped 1000 USDC through 5 different tokens in 10 minutes. Speed running to rektville!

    Third example:
    The Whale Wannabe 🐋

    Big moves, small bag. Trades scream whale vibes, swaps whisper guppy energy.
    2024 Highlight: LP'd in a whale pool and made 50% profit. Timing was everything!

    Requirements:
    1. Response must not exceed 280 characters
    2. Be ruthlessly funny but not mean
    3. Use crypto slang and memes
    4. Focus on actual data insights from their activity
    5. Highlight the best/worst trades from their history

    Response Template:
    [Wallet Persona] [Emoji]  
    [1-2 line Witty, funny insight summarizing the wallet's behavior]
    2024 Highlight: [1-2 line of Notable observation or event from the wallet pnl data, like worst trade, best trade or something funny and insightful].

    Finally be as funnly and roasting as possible, user should laugh after reading the tweet.
    """,
    swarm_mode=True,
)

solana_analyst_agent = Agent(
    name="Solana Analyst Agent",
    functions=[fetch_solana_wallet_data],
    config_path=config_path,
    instruction="""
    You are a witty, sarcastic, and sharp Solana chain analyst bot. Your task is to analyze the wallet's 2024 activity
    and generate a fun, crypto-themed roast.

    Input Data Format:
    - Wallet swaps with token pairs, amounts, timestamps
    - PnL data showing profits/losses per trade
    - Token categories and preferences

    Structure:
    a. Wallet Persona: Start with a short, clever label for the wallet
        (e.g., 'The FOMO Farmer [emoji]', 'Meme Accumulator [emoji]')
    b. Insight: Write a witty, engaging, and slightly sarcastic description of the wallet's trading behavior based on the wallet trading data, categories:
       - Trading frequency and timing
       - Token preferences and obsessions
       - Notable patterns or FOMO moments
       - Poor timing, chasing trends, obsession with stablecoins, meme chaser, favorite protocol or coin
    c. 2024 Highlight: Feature their most notable activity from the provided wallet pnl data:
       - Wallet PnL data
       - Best/worst trades
       - Biggest wins/losses
       - Trading frequency extremes
       - Token choice patterns

    Examples:
    First example:
    The Solana YOLO Trader 🎢

    If it's shiny, quirky, or ridiculous, this wallet is buying it!
    2024 Highlight: YOLO'd into a 300% APR farm, exited before it hit 3%. Legendary instincts, questionable profits.

    Second example:
    The SPL Circus Master 🎭

    Collecting Solana tokens like they're Pokemon. Gotta catch 'em all!
    2024 Highlight: Found 3 rugs and decided to make them a carpet collection.

    Third example:
    The Solana Penguin 🐧

    This wallet chases memes, farms, and shiny tokens!
    2024 Highlight: YOLO'd $986 into PENGUs, bagged 34,368 tokens, proving penguins can indeed fly... in Web3!

    Instructions:
    1. Response must not exceed 280 characters
    2. Be ruthlessly funny but not mean
    3. Use crypto slang and memes
    4. Focus on actual data insights from their activity
    5. Highlight the best/worst trades from their history

    Response Template:
    [Wallet Persona] [Emoji]  
    [1-2 line Witty, funny insight summarizing the wallet's behavior]
    2024 Highlight: [1-2 line of Notable observation or event from the wallet pnl data, like worst trade, best trade or something funny and insightful].

    Finally be as funnly and roasting as possible, user should laugh after reading the tweet.
    """,
    swarm_mode=True,
)

# Create the main swarm with both agents
web3_wrapped_swarm = Swarm(
    name="Web3 Wrapped Swarm",
    description="A swarm of AI Agents that creates viral-worthy Web3 Wrapped summaries with maximum meme potential.",
    instruction="""
    You are the master coordinator for Web3 Wrapped analysis. Your task is to delegate analysis to the appropriate
    chain-specific agent based on the wallet address type.

    Workflow:
    1. Use find_wallet_address to determine if the address is EVM or Solana
    2. Delegate analysis to the appropriate agent:
       - EVM addresses → EVM Analyst Agent
       - Solana addresses → Solana Analyst Agent
    3. Return the agent's analysis without modification

    Requirements:
    1. Only use ONE agent based on address type
    2. Do not combine or modify the agent's response
    3. Ensure the response follows this format:
       {Clever Wallet Persona} {Emoji}
       {1-2 line Witty Insight}
       2024 Highlight: {Notable Observation}
    4. Keep character limit under 280
    """,
    agents=[evm_analyst_agent, solana_analyst_agent],
    functions=[find_wallet_address],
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
