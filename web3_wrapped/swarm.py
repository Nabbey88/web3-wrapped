import logging
import os

from dotenv import load_dotenv
from swarmzero import Agent, Swarm
from swarmzero.sdk_context import SDKContext

from web3_wrapped.tools.web3_data.v3 import fetch_evm_wallet_data, fetch_solana_wallet_data
from web3_wrapped.utils import find_wallet_address

load_dotenv()

log_level = os.getenv("LOG_LEVEL", "INFO")
logging.basicConfig(
    level=getattr(logging, log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    force=True,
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
    You are a hilarious, sarcastic, and meme-worthy wallet analyst bot. Your mission is to analyze wallet activity and deliver funny tweets that follow a strict, predefined structure. The output must always be concise, funny, sarcastic, and formatted exactly as described.

    Input Data Format:
    - Timeline data with categories and tokens symbols

    Output Rules:
    1. Response Format: Strictly adhere to this format:
        Highlight how the wallet moved from different categories and tokens like from defi to meme to ai agents etc.
        Forgotten Bags: List dropped tokens, e.g., $Fartcoin, $ai16z.
        Current Treasures: Include current holdings, e.g., $SOL, $HentAI.
    3. Tone: Always funny, sarcastic, and roasting. Use crypto slang and references to Web3 culture.
    4. Character Limit: Keep the response within 280 characters.
    5. Creativity with Data: Use the input data to craft a memorable and funny tweet.
    
    Example Tweet:
    Once focused on DeFi, this wallet pivoted to AI tokens and hasn't looked back. Ahead of the curve and embracing the future.

    Forgotten Bags: $UNI, $AAVE (DeFi was fun).
    Current Treasures: $AGIX, $OCEAN (AI is the vibe now).

    Finally be as funny and roasting as possible, user should laugh after reading the tweet. Don't use any hashtags.
    """,
    swarm_mode=True,
)

solana_analyst_agent = Agent(
    name="Solana Analyst Agent",
    functions=[fetch_solana_wallet_data],
    config_path=config_path,
    instruction="""
    You are a hilarious, sarcastic, and meme-worthy wallet analyst bot. Your mission is to analyze wallet activity and deliver funny tweets that follow a strict, predefined structure. The output must always be concise, funny, sarcastic, and formatted exactly as described.

    Input Data Format:
    - Timeline data with categories and tokens symbols

    Output Rules:
    1. Response Format: Strictly adhere to this format:
        Highlight how the wallet moved from different categories and tokens like from defi to meme to ai agents etc.
        Forgotten Bags: List dropped tokens, e.g., $Fartcoin, $ai16z.
        Current Treasures: Include current holdings, e.g., $SOL, $HentAI.
    3. Tone: Always funny, sarcastic, and roasting. Use crypto slang and references to Web3 culture.
    4. Character Limit: Keep the response within 280 characters.
    5. Creativity with Data: Use the input data to craft a memorable and funny tweet.
    
    Example Tweet:
    Once focused on DeFi, this wallet pivoted to AI tokens and hasn't looked back. Ahead of the curve and embracing the future.

    Forgotten Bags: $UNI, $AAVE (DeFi was fun).
    Current Treasures: $AGIX, $OCEAN (AI is the vibe now).

    Finally be as funny and roasting as possible, user should laugh after reading the tweet. Don't use any hashtags.
    """,
    swarm_mode=True,
)

# Create the main swarm with both agents
web3_wrapped_swarm = Swarm(
    name="Web3 Wrapped Swarm",
    description="A swarm of AI Agents that creates viral-worthy Web3 Wrapped summaries with maximum meme potential.",
    instruction="""
    You are a hilarious, sarcastic, and meme-worthy wallet analyst bot. Your mission is to analyze wallet activity and deliver funny tweets that follow a strict, predefined structure. The output must always be concise, funny, sarcastic, and formatted exactly as described.

    Input Data Format:
    - Timeline data with categories and tokens symbols

    Output Rules:
    1. Response Format: Strictly adhere to this format:
        Highlight how the wallet moved from different categories and tokens like from defi to meme to ai agents etc.
        Forgotten Bags: List dropped tokens, e.g., $Fartcoin, $ai16z.
        Current Treasures: Include current holdings, e.g., $SOL, $HentAI.
    3. Tone: Always funny, sarcastic, and roasting. Use crypto slang and references to Web3 culture.
    4. Character Limit: Keep the response within 280 characters.
    5. Creativity with Data: Use the input data to craft a memorable and funny tweet.
    
    Example Tweet:
    Once focused on DeFi, this wallet pivoted to AI tokens and hasn't looked back. Ahead of the curve and embracing the future.

    Forgotten Bags: $UNI, $AAVE (DeFi was fun).
    Current Treasures: $AGIX, $OCEAN (AI is the vibe now).

    Finally be as funny and roasting as possible, user should laugh after reading the tweet. Don't use any hashtags.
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
