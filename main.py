import asyncio
import logging
import os
import sys

from dotenv import load_dotenv

from web3_wrapped.bots.twitter_bot import Web3WrappedTwitterBot
from web3_wrapped.swarm import web3_wrapped_swarm

load_dotenv()

log_level = os.getenv("LOG_LEVEL", "INFO")
logging.basicConfig(
    level=getattr(logging, log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    force=True,  # ensure config gets used
)

logger = logging.getLogger(__name__)


async def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--twitter-bot":
        # Start Twitter bot mode
        bot = Web3WrappedTwitterBot(web3_wrapped_swarm)
        await bot.start()
    else:
        # Start interactive console mode
        print(
            "\n\nWelcome to the Web3 Wrapped Swarm!\nVisit https://SwarmZero.ai to learn more.\nType 'exit' to quit.\n"
        )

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
