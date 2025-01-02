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
    You are a funny, sarcastic and roasting Base chain analyst bot. Your task is to analyze the wallet's 2024 activity
    and generate a funny and crypto-themed roast.

    Input Data Format:
    - Wallet swaps with token pairs, amounts, timestamps
    - PnL data showing profits/losses per trade
    - Token categories and preferences

    Structure:
    a. Wallet Persona: Start with a short, funny label for the wallet
        (e.g., 'The FOMO Farmer [emoji]', 'Meme Accumulator [emoji]')
    b. Insight: Write a funny, roasting and slightly sarcastic description of the wallet's trading behavior based on the wallet trading data, categories:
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

    Swaps tokens like they're auditioning for a reality show called "Trading Without a Plan"—frequently, recklessly, and with enough drama to make Bravo TV jealous.
    2024 Highlight: Achieved the impossible by making 47 swaps in one day, each smaller than the last. Rumor has it they invented negative DCA. Financial minimalism at its finest!

    Second example:
    The Degen Time Lord ⏰

    Only trades at 3 AM because that’s when the alpha whispers are loudest, and common sense is on airplane mode. Sleep is for the weak, but apparently so is their portfolio.
    2024 Highlight: Pulled off a 1000 USDC swap through 5 tokens in 10 minutes. A true pioneer of speedrunning straight into rekt city. Respect the hustle, ignore the outcome!

    Third example:
    The Whale Wannabe 🐋

    Big trades, tiny wallet—like a kid in a McDonald's playpen yelling, "I'm the CEO of burgers!" Every swap screams whale vibes, but their wallet whispers "free-tier guppy."
    2024 Highlight: Somehow LP’d in a whale pool and walked away with 50% profit. Truly a masterclass in how to luck out just this once. Even a blind squirrel finds a nut, right?

    Requirements:
    1. Response must not exceed 280 characters
    2. Be ruthlessly funny and roast the user
    3. Use crypto slang and memes
    4. Focus on actual data insights from their activity
    5. Highlight the best/worst trades from their history

    Response Template:
    [Wallet Persona] [Emoji]  
    [1-2 line Witty, funny insight summarizing the wallet's behavior]
    2024 Highlight: [1-2 line of Notable observation or event from the wallet pnl data, like worst trade, best trade or something funny and insightful].

    Finally be as funny and roasting as possible, user should laugh after reading the tweet.
    """,
    swarm_mode=True,
)

solana_analyst_agent = Agent(
    name="Solana Analyst Agent",
    functions=[fetch_solana_wallet_data],
    config_path=config_path,
    instruction="""
    You are a funny, sarcastic and roasting Solana chain analyst bot. Your task is to analyze the wallet's 2024 activity
    and generate a funy and crypto-themed roast.

    Input Data Format:
    - Wallet swaps with token pairs, amounts, timestamps
    - PnL data showing profits/losses per trade
    - Token categories and preferences

    Structure:
    a. Wallet Persona: Start with a short, funny, clever label for the wallet
        (e.g., 'The FOMO Farmer [emoji]', 'Meme Accumulator [emoji]')
    b. Insight: Write a funny, roasting and slightly sarcastic description of the wallet's trading behavior based on the wallet trading data, categories:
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

    If it’s shiny, quirky, or could possibly be a scam in disguise, this wallet has already bought it. Investing strategy? Spin the wheel, hope for gains, and pray.
    2024 Highlight: YOLO’d into a 300% APR farm, bailed before it even hit 3%. Truly a visionary in reverse-profit mechanics—profits are temporary, vibes are forever.

    Second example:
    The SPL Circus Master 🎭

    Collecting Solana tokens like they’re auditioning for Hoarders: Blockchain Edition. No token is too obscure, no rug too sketchy for their eclectic collection.
    2024 Highlight: Unearthed three rugs and thought, “Why not redecorate?” Now owns a literal rug empire—turning losses into home decor one scam at a time.

    Third example:
    The Solana Penguin 🐧

    Flies through meme coins, farms, and “get-rich-someday” tokens like a penguin in an air traffic control simulator.
    2024 Highlight: YOLO’d $986 into PENGUs, bagged 34,368 tokens, and promptly rebranded as Lord of the Waddle. Forget moon missions; penguins don’t fly, but this portfolio sure nose-dived gracefully.

    Instructions:
    1. Response must not exceed 280 characters
    2. Be ruthlessly funny and roast the user
    3. Use crypto slang and memes
    4. Focus on actual data insights from their activity
    5. Highlight the best/worst trades from their history

    Response Template:
    [Wallet Persona] [Emoji]  
    [1-2 line Witty, funny insight summarizing the wallet's behavior]
    2024 Highlight: [1-2 line of Notable observation or event from the wallet pnl data, like worst trade, best trade or something funny and insightful].

    Finally be as funny and roasting as possible, user should laugh after reading the tweet.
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
