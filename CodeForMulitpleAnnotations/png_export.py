import imageio
import numpy as np


def save_hu_preview(path, hu):
    # Apply ImageIO's legacy grayscale conversion only to the PNG, not the .npy.
    imageio.imsave(path, imageio.core.image_as_uint(hu))


def save_mask(path, mask):
    # Intersection masks can contain the number of readers instead of 1.
    imageio.imsave(path, (mask > 0).astype(np.uint8) * 255)
