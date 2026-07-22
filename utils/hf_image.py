import requests
from PIL import Image
from io import BytesIO
from urllib.parse import quote


def generate_image(prompt):
    """
    Generate image using Pollinations AI (Free, No API Key)
    """

    prompt = quote(prompt)

    url = f"https://image.pollinations.ai/prompt/{prompt}"

    response = requests.get(url, timeout=300)

    response.raise_for_status()

    image = Image.open(BytesIO(response.content))

    return image