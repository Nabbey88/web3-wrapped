import logging
import os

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
        address = "0xcB1C1FdE09f811B294172696404e88E658659905"

        logger.info(f"Analyzing wallet: {address}")
        resp = analyzer.analyze(address)

        logger.info("\n=== Analysis Results ===")
        logger.info(f"Persona: {resp['persona']}")
        logger.info(f"Description: {resp['description']}")
        logger.info("\nScores:")
        for key, value in resp["scores"].items():
            logger.info(f"  {key}: {value:.2f}")
        logger.info("\nMetrics:")
        for category, metrics in resp["metrics"].items():
            logger.info(f"\n  {category.replace('_', ' ').title()}:")
            if isinstance(metrics, dict):
                for k, v in metrics.items():
                    logger.info(f"    {k}: {v}")
            elif isinstance(metrics, list):
                logger.info(f"    {metrics}")
            else:
                logger.info(f"    {metrics}")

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
