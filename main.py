import logging
import os
import pprint

from dotenv import load_dotenv

# Load env variables first
load_dotenv()

# Configure logging once
log_level = os.getenv("LOG_LEVEL", "INFO")
logging.basicConfig(
    level=getattr(logging, log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    force=True,  # This ensures our config is used
)

logger = logging.getLogger(__name__)
wallet_logger = logging.getLogger("wallet_analyzer")

from swarmzero import Agent

from wallet_analyzer import WalletAnalyzer

if __name__ == "__main__":
    try:
        logger.info("Starting wallet analysis...")
        analyzer = WalletAnalyzer()
        address = "0x95222290DD7278Aa3Ddd389Cc1E1d165CC4BAfe5"

        logger.info(f"Analyzing wallet: {address}")
        resp = analyzer.analyze(address)

        logger.info("\n=== Analysis Results ===")
        logger.info(f"Persona: {resp['persona']}")
        logger.info(f"Activity Level: {resp['scores']['activity_level']:.2f}")
        logger.info(f"Risk Appetite: {resp['scores']['risk_appetite']:.2f}")
        logger.info(f"Protocol Usage: {resp['scores']['protocol_usage']:.2f}")
        logger.info("=== Full Response ===")
        pprint.pprint(resp)

    except Exception as e:
        logger.error(f"Error during analysis: {str(e)}")
        raise

"""
    my_agent = Agent(
        name="Web3 Wrapped Agent",
        functions=[analyzer.analyze],
        config_path="./swarmzero_config.toml",
        instruction="Analyze crypto wallet data to provide user personas and recommendations.",
        chat_only_mode=True,
    )

    # my_agent.run()  # see agent API at localhost:8000/docs
    import asyncio

    response = asyncio.run(my_agent.chat("What is https://swarmzero.ai all about?"))
    print(response)
"""
