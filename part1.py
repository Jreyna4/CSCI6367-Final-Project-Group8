"""
part1.py
---------
Problem I – FFT analysis, downsampling, interpolation, and MSE.

"""

from pathlib import Path
import numpy as np
import cv2
import matplotlib.pyplot as plt
from utils.io_helpers import imread_gray, show_and_save

OUT = Path("outputs/part1")


def fft2_images(img):
    """Compute the FFT and FFT-shift of the image and return useful arrays."""
    pass


def pad_freq_to_size(F_shift_small, target_shape):
    """Zero-pad the smaller centered frequency matrix to the desired shape."""
    pass


def mse_norm(a, b):
    """Compute normalized mean squared error between two images."""
    pass


def run_part1(image_path: str):
    """
    Main routine for Problem I.

    Steps (to be implemented):
      1. Load and display the original CT image.
      2. Compute FFT magnitude/phase and FFT-shifted versions.
      3. Downsample the image to half size.
      4. Perform frequency-domain interpolation (zero-padding + inverse FFT).
      5. Perform spatial-domain interpolation (e.g., bilinear resize).
      6. Compute and display MSE for both methods.
    """
    pass
