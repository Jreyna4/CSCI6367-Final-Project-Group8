"""
part2.py
---------
Problem II – Denoising and edge detection.
"""

from pathlib import Path
import numpy as np
import cv2
import matplotlib.pyplot as plt
from utils.io_helpers import imread_gray, show_and_save

OUT = Path("outputs/part2")


def add_gaussian_noise(img, sigma=20.0):
    """Optionally add Gaussian noise to an image."""
    pass


def run_part2(image_path: str, add_noise: bool = False):
    """
    Main routine for Problem II.

    Steps (to be implemented):
      1. Load the image (and optionally add noise).
      2. Apply chosen denoising methods (e.g., Gaussian, Median, Bilateral).
      3. Perform edge detection (e.g., Canny, Sobel, or Prewitt).
      4. Display and compare results.
    """
    pass
