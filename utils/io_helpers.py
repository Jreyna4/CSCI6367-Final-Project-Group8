"""
io_helpers.py
--------------
Helper utilities for image loading, saving, and plotting.
(using OpenCV, Matplotlib, or NumPy as needed).
"""

from pathlib import Path
import cv2
import matplotlib.pyplot as plt


def ensure_dir(path: Path):
    """Ensure that a given directory exists (create it if missing)."""
    pass


def imread_gray(path_str: str):
    """
    Read an image in grayscale mode from the given path.
    Returns:
        img (numpy.ndarray): 2D grayscale image array.
    """
    pass


def imsave_gray(path: Path, img):
    """
    Save a grayscale image to disk at the given path.
    Args:
        path (Path): Destination path.
        img (numpy.ndarray): Image data.
    """
    pass


def show_and_save(path: Path, fig):
    """
    Display and/or save a Matplotlib figure to the provided path.
    Args:
        path (Path): Destination file path.
        fig (matplotlib.figure.Figure): Figure to save.
    """
    pass
