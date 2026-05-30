"""
TermArt - A powerful terminal ASCII art generator with TUI interface.

Convert text and images to beautiful ASCII art with multiple styles and colors.
"""

__version__ = "1.0.0"
__author__ = "SOLO Agent"
__license__ = "MIT"

from termart.generator import ASCIIGenerator
from termart.styles import Style, get_style
from termart.image_converter import ImageToASCII

__all__ = [
    "ASCIIGenerator",
    "ImageToASCII",
    "Style",
    "get_style",
]
