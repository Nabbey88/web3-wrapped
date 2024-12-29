import logging
import os

from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Configure logging
log_level = os.getenv("LOG_LEVEL", "INFO")
logging.basicConfig(
    level=getattr(logging, log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

# Initialize OpenAI client
client = OpenAI()
size: str = "256x256"
model: str = "dall-e-2"


def text_to_image_openai(
    prompt: str,
) -> str:
    """
    Generate an image from a text prompt using OpenAI's DALL-E.

    Args:
        prompt (str): The text prompt to guide image generation

    Returns:
        str: URL of the generated image

    Raises:
        Exception: If API request fails
    """
    try:
        logger.info(f"Sending text-to-image request with prompt: '{prompt}'")

        response = client.images.generate(
            model=model,
            prompt=prompt,
            n=1,  # Number of images to generate
            size=size,
            # Optional parameters:
            # quality="standard",  # or "hd" for DALL-E 3
            # style="vivid",  # or "natural" for DALL-E 3
        )

        image_url = response.data[0].url
        logger.info(f"Successfully generated image: {image_url}")
        return image_url

    except Exception as e:
        logger.error(f"Failed to generate image: {str(e)}")
        raise Exception(f"Failed to generate image: {str(e)}")
