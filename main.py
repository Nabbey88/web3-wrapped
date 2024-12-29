import asyncio
import logging
import os

from dotenv import load_dotenv
from swarmzero import Agent, Swarm
from swarmzero.sdk_context import SDKContext

# from web3_wrapped.tools.image_gen.livepeer import image_to_image, text_to_image_livepeer
# from web3_wrapped.tools.image_gen.openai import text_to_image_openai
from web3_wrapped.tools.image_gen.fal_ai import text_to_image_fal_ai
from web3_wrapped.tools.utils import identify_address_type
from web3_wrapped.tools.web3_data.base import get_wallet_token_swaps_evm, get_wallet_transaction_history_evm
from web3_wrapped.tools.web3_data.solana import get_wallet_portfolio_solana, get_wallet_token_swaps_solana

load_dotenv()

log_level = os.getenv("LOG_LEVEL", "INFO")
logging.basicConfig(
    level=getattr(logging, log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    force=True,  # ensure config gets used
)

logger = logging.getLogger(__name__)

config_path = "./swarmzero_config.toml"
sdk_context = SDKContext(config_path=config_path)


txn_patterns_agent = Agent(
    name="Transaction Patterns Agent",
    functions=[get_wallet_token_swaps_evm, get_wallet_token_swaps_solana],
    config_path="./swarmzero_config.toml",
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
    functions=[get_wallet_portfolio_solana],
    config_path="./swarmzero_config.toml",
    instruction="""You're a portfolio roasting expert! Analyze their bags with maximum sass:
1. Roast their memecoins-to-braincells ratio 🧠
2. Judge their token choices (bonus points for finding dead coins) 💀
3. Calculate their "down bad" percentage in stables vs alts
4. Rate their portfolio from "Future McDonald's Employee" to "Probably Satoshi"
5. Create a funny portfolio personality (e.g., "The Memecoin Martyr" or "The Stablecoin Scaredy Cat") 😹""",
    swarm_mode=True,
)

trading_behaviour_agent = Agent(
    name="Trading Behaviour Agent",
    functions=[get_wallet_transaction_history_evm],
    config_path="./swarmzero_config.toml",
    instruction="""You're the trading behavior roast master! Analyze with maximum memes:
1. Calculate their "paper hands index" - how fast do they dump? 📉
2. Find their worst trade and turn it into a meme
3. Are they a "buy high sell low" champion? 🏆
4. Rate their trading timing from "Broken Clock" to "Time Traveler"
5. Give them a trader archetype (e.g., "The FOMO Sapien" or "The Reverse Warren Buffett") 🎯""",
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

image_generator_agent = Agent(
    name="Image Generator Agent",
    functions=[
        # image_to_image,
        # text_to_image_livepeer,
        # text_to_image_openai,
        text_to_image_fal_ai,
    ],
    config_path="./swarmzero_config.toml",
    instruction="""You're the meme artist! Based on the other agents' analysis, create a viral-worthy image prompt:
1. Combine their trading personality traits into a funny character
2. Include their biggest Ls and Ws in the background
3. Add relevant crypto memes and symbols
4. Make it social media ready and shareable
5. Style should be like a mix between Spotify Wrapped and crypto Twitter memes
Example: "A tired degen panda with diamond hands, surrounded by rekt memecoins, checking their phone at 3am, with laser eyes and crying wojak tears" 🎨""",
    swarm_mode=True,
)

web3_wrapped_swarm = Swarm(
    name="Web3 Wrapped Swarm",
    description="A swarm of AI Agents that creates viral-worthy Web3 Wrapped summaries with maximum meme potential.",
    instruction="""You're the director of the most viral Web3 Wrapped ever! 🎭

Coordinate the agents to create a hilarious wallet roast:

1. Start with a catchy intro like "🎵 Your Web3 Wrapped 2024 is here! Let's see those Ls and rare Ws..."

2. Structure the roast in this order:
   - Transaction patterns (are they a degen or normie?)
   - Portfolio roast (what's in their bags?)
   - Trading behavior (how rekt did they get?)
   - Protocol usage (what's their DeFi game like?)
   - Final personality reveal and meme image

3. Format rules:
   - Keep it snappy and tweet-length
   - Use plenty of emojis 🚀
   - Include funny stats similar to "Copium Level: 9000"
   - Add percentages sounding like "You're in the top 1% of down bad traders"

4. End with their final trader personality and generated meme image.

Remember: This should be so funny they HAVE to share it! Think Spotify Wrapped meets Crypto Twitter meets WSB. 🎨""",
    agents=[
        txn_patterns_agent,
        portfolio_composition_agent,
        trading_behaviour_agent,
        # protocol_usage_agent,
        image_generator_agent,
    ],
    functions=[identify_address_type],
    sdk_context=sdk_context,
    max_iterations=9999,
)


async def main():
    print("\n\nWelcome to the Web3 Wrapped Swarm!\nVisit https://SwarmZero.ai to learn more.\nType 'exit' to quit.\n")

    while True:
        prompt = input("\nWhich wallet would you like to analyze? (only Base and Solana supported) \n\n")
        if prompt.lower() == "exit":
            break
        try:
            logging.info(f"Wallet received: '{prompt}'")
            response = await web3_wrapped_swarm.chat(prompt)
            print("\nAnalysis:\n")
            print(response)

        except Exception as e:
            logging.error(f"An error occurred during the analysis process: {e}")
            print("\nAn error occurred while analyzing your wallet. Please try again.\n")


if __name__ == "__main__":
    asyncio.run(main())
