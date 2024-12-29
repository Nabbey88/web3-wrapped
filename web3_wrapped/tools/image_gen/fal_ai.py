import logging
import os

import fal_client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Configure logging
log_level = os.getenv("LOG_LEVEL", "INFO")
logging.basicConfig(
    level=getattr(logging, log_level),
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)
logger = logging.getLogger(__name__)

# # Constants
# FAL_API_KEY = os.getenv("FAL_KEY")
# FAL_API_URL = os.getenv("FAL_API_URL")
# model = "flux/schnell"

# if not FAL_API_KEY:
#     raise ValueError("FAL_KEY not found in environment variables")


width = 256
height = 256
num_inference_steps = 4
num_images = 1
enable_safety_checker = True


def text_to_image_fal_ai(prompt: str) -> str:
    """
    Generate an image from a text prompt using Fal.ai's Schnell model.

    Args:
        prompt (str): The text prompt to guide image generation

    Returns:
        str: URL of the generated image

    Raises:
        Exception: If API request fails
    """
    try:

        def on_queue_update(update):
            if isinstance(update, fal_client.InProgress):
                for log in update.logs:
                    logger.debug(f"Queue update: {log['message']}")

        logger.info(f"Sending text-to-image request with prompt: '{prompt}'")

        result = fal_client.subscribe(
            "fal-ai/flux/schnell",
            arguments={
                "prompt": prompt,
                "image_size": {"width": width, "height": height},
                "num_inference_steps": num_inference_steps,
                "num_images": num_images,
                "enable_safety_checker": enable_safety_checker,
            },
            with_logs=True,
            on_queue_update=on_queue_update,
        )

        if not result.get("images"):
            logger.error("No images in response")
            raise Exception("No images generated")

        image_url = result["images"][0]["url"]
        logger.info(f"Successfully generated image: {image_url}")
        return image_url

    except Exception as e:
        logger.error(f"Failed to generate image: {str(e)}")
        raise Exception(f"Failed to generate image: {str(e)}")
