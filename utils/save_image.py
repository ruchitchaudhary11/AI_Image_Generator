import os
from datetime import datetime

def save_image(image):

    folder = "generated_images"

    os.makedirs(folder, exist_ok=True)

    filename = datetime.now().strftime("%Y%m%d_%H%M%S") + ".png"

    path = os.path.join(folder, filename)

    image.save(path)

    return path