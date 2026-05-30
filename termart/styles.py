"""
ASCII Art Styles - Predefined character sets for different visual effects.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Dict, List


class StyleType(Enum):
    """Available ASCII art style types."""
    BLOCK = "block"
    SHADOW = "shadow"
    OUTLINE = "outline"
    DOTS = "dots"
    BINARY = "binary"
    GRADIENT = "gradient"
    MINIMAL = "minimal"
    BANNER = "banner"
    SLANT = "slant"
    STANDARD = "standard"


@dataclass
class Style:
    """Represents an ASCII art style with character mappings."""
    name: str
    description: str
    charset: str
    density_chars: str  # Characters ordered by visual density (light to dark)
    
    def get_density_char(self, level: float) -> str:
        """
        Get character based on density level (0.0 to 1.0).
        
        Args:
            level: Density level between 0.0 (lightest) and 1.0 (darkest)
            
        Returns:
            Character representing the density
        """
        if level < 0 or level > 1:
            level = max(0, min(1, level))
        
        index = int(level * (len(self.density_chars) - 1))
        return self.density_chars[index]


# Predefined styles
STYLES: Dict[str, Style] = {
    "block": Style(
        name="Block",
        description="Bold block-style characters for strong visual impact",
        charset="█▓▒░ ",
        density_chars=" ░▒▓█"
    ),
    "shadow": Style(
        name="Shadow",
        description="Shadow effect with gradient characters",
        charset="▀▄█▌▐■□▪▫",
        density_chars=" ▫▪□■▐▌█▄▀"
    ),
    "outline": Style(
        name="Outline",
        description="Clean outline style with border characters",
        charset="╔╗╚╝║═╬╣╠╦╩",
        density_chars=" ═║╠╣╦╩╬╔╗╚╝"
    ),
    "dots": Style(
        name="Dots",
        description="Dot-matrix style for subtle effects",
        charset="⣿⡇⠏⠉⠀",
        density_chars="⠀⠉⠏⡇⣿"
    ),
    "binary": Style(
        name="Binary",
        description="Binary-style with 0s and 1s",
        charset="01",
        density_chars="01"
    ),
    "gradient": Style(
        name="Gradient",
        description="Smooth gradient with extended character set",
        charset=" .:-=+*#%@",
        density_chars=" .:-=+*#%@"
    ),
    "minimal": Style(
        name="Minimal",
        description="Minimal characters for clean output",
        charset=" .-+*#",
        density_chars=" .-+*#"
    ),
    "banner": Style(
        name="Banner",
        description="Large banner-style letters",
        charset="#",
        density_chars=" #"
    ),
    "slant": Style(
        name="Slant",
        description="Slanted italic-style characters",
        charset="/\\|_",
        density_chars=" _/\\|"
    ),
    "standard": Style(
        name="Standard",
        description="Standard ASCII characters",
        charset="@%#*+=-:. ",
        density_chars=" .:-=+*#%@"
    ),
}

# FIGlet-style font definitions for text rendering
FIGLET_FONTS: Dict[str, List[str]] = {
    "standard": [
        # A-Z patterns (simplified for demo)
        # Each letter is defined as a list of strings
    ],
    "banner": [
        # Banner font patterns
    ],
    "block": [
        # Block font patterns
    ],
}


def get_style(style_name: str) -> Style:
    """
    Get a style by name.
    
    Args:
        style_name: Name of the style (e.g., 'block', 'shadow', 'gradient')
        
    Returns:
        Style object
        
    Raises:
        ValueError: If style name is not found
    """
    style_name = style_name.lower()
    if style_name not in STYLES:
        available = ", ".join(STYLES.keys())
        raise ValueError(f"Style '{style_name}' not found. Available styles: {available}")
    return STYLES[style_name]


def list_styles() -> List[str]:
    """
    List all available style names.
    
    Returns:
        List of style names
    """
    return list(STYLES.keys())


def get_style_info(style_name: str) -> str:
    """
    Get detailed information about a style.
    
    Args:
        style_name: Name of the style
        
    Returns:
        Formatted string with style information
    """
    style = get_style(style_name)
    return f"""
Style: {style.name}
Description: {style.description}
Characters: {style.charset}
Density chars: {style.density_chars}
"""
