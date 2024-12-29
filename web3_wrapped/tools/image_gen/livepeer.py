import logging
import os
from pathlib import Path

import requests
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

# Constants
LIVEPEER_API_KEY = os.getenv("LIVEPEER_API_KEY")
LIVEPEER_API_URL = os.getenv("LIVEPEER_API_URL")

if not LIVEPEER_API_KEY:
    raise ValueError("LIVEPEER_API_KEY not found in environment variables")

# Available models
img2img_models = [
    "timbrooks/instruct-pix2pix",
    "ByteDance/SDXL-Lightning",
    "SG161222/RealVisXL_V4.0",
    "SG161222/RealVisXL_V4.0_Lightning",
    "stabilityai/sd-turbo",
    "stabilityai/sdxl-turbo",
]
# Default image path relative to project root where main.py is run
image_path = "web3_wrapped/tools/image_gen/nomy_club_avatar_400x400.png"
model_id: str = img2img_models[0]


def image_to_image(prompt: str) -> str:
    """
    Transform an image based on a text prompt using the Livepeer AI API.

    Args:
        prompt (str): The text prompt to guide image generation

    Returns:
        str: URL of the generated image

    Raises:
        ValueError: If image file doesn't exist
        Exception: If API request fails
    """
    if not Path(image_path).is_file():
        logger.error(f"Image file not found: {image_path}")
        raise ValueError(f"Image file not found: {image_path}")

    try:
        # Prepare the multipart form data
        files = {"image": (Path(image_path).name, open(image_path, "rb"), "image/png")}

        data = {
            "model_id": model_id,
            "prompt": prompt,
        }

        headers = {"Authorization": f"Bearer {LIVEPEER_API_KEY}"}

        logger.info(f"Sending image-to-image request with prompt: '{prompt}'")
        response = requests.post(
            LIVEPEER_API_URL + "/image-to-image",
            files=files,
            data=data,
            headers=headers,
        )
        response.raise_for_status()

        result = response.json()

        if not result.get("images"):
            logger.error("No images in response")
            raise Exception("No images generated")

        image_url = result["images"][0]["url"]
        logger.info(f"Successfully generated image: {image_url}")
        return image_url

    except requests.exceptions.RequestException as e:
        logger.error(f"API request failed: {str(e)}")
        if hasattr(e.response, "text"):
            logger.error(f"Response text: {e.response.text}")
        raise Exception(f"Failed to generate image: {str(e)}")
    except Exception as e:
        logger.error(f"Unexpected error during image generation: {str(e)}")
        raise


def text_to_image_livepeer(prompt: str) -> str:
    """
    Generate an image from a text prompt using the Livepeer AI API.

    Args:
        prompt (str): The text prompt to guide image generation

    Returns:
        str: URL of the generated image

    Raises:
        Exception: If API request fails
    """
    try:
        data = {
            "model_id": model_id,
            "prompt": prompt,
        }

        headers = {"Authorization": f"Bearer {LIVEPEER_API_KEY}", "Content-Type": "application/json"}

        logger.info(f"Sending text-to-image request with prompt: '{prompt}'")
        response = requests.post(
            LIVEPEER_API_URL + "/text-to-image",
            json=data,
            headers=headers,
        )
        response.raise_for_status()

        result = response.json()

        if not result.get("images"):
            logger.error("No images in response")
            raise Exception("No images generated")

        image_url = result["images"][0]["url"]
        logger.info(f"Successfully generated image: {image_url}")
        return image_url

    except requests.exceptions.RequestException as e:
        logger.error(f"API request failed: {str(e)}")
        if hasattr(e.response, "text"):
            logger.error(f"Response text: {e.response.text}")
        raise Exception(f"Failed to generate image: {str(e)}")
    except Exception as e:
        logger.error(f"Unexpected error during image generation: {str(e)}")
        raise
