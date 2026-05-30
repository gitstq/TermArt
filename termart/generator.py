"""
ASCII Art Generator - Core text to ASCII art conversion engine.
"""

from typing import Dict, List, Optional, Tuple
from termart.styles import Style, get_style, STYLES


class ASCIIGenerator:
    """
    Main ASCII art generator class.
    
    Converts text to ASCII art using various styles and fonts.
    """
    
    # Large font definitions for text rendering
    # Each letter is defined as a tuple of strings representing rows
    LARGE_FONT: Dict[str, Tuple[str, ...]] = {
        "A": (
            "   ▄█▄   ",
            "  ▄▀  ▀▄  ",
            " ▄▀    ▀▄ ",
            "▄████████▄",
            "▀▄      ▄▀",
            "  ▀▄▄▄▄▄▀  ",
        ),
        "B": (
            "▄████████▄ ",
            "▀▄      ▀▄",
            " ▄████████▄",
            "▀▄      ▄▀",
            "▀▄      ▄▀",
            " ▀██████▀ ",
        ),
        "C": (
            " ▄██████▄ ",
            "▄▀      ▀▄",
            "▀▄       ▀",
            "▀▄       ▄",
            " ▀▄▄▄▄▄▄▀ ",
            "          ",
        ),
        "D": (
            "▄████████▄ ",
            "▀▄      ▀▄",
            "▀▄       ▀▄",
            "▀▄       ▄▀",
            " ▀██████▀  ",
            "           ",
        ),
        "E": (
            "▄█████████▄",
            "▀▄        ▀",
            " ▄██████▄  ",
            "▀▄        ▄",
            "▀▄        ▄",
            " ▀████████▀",
        ),
        "F": (
            "▄█████████▄",
            "▀▄        ▀",
            " ▄██████▄  ",
            "▀▄         ",
            "▀▄         ",
            " ▀▀        ",
        ),
        "G": (
            " ▄██████▄ ",
            "▄▀      ▀▄",
            "▀▄   ████▄",
            "▀▄      ▄▀",
            " ▀██████▀ ",
            "          ",
        ),
        "H": (
            "▄▄      ▄▄",
            "▀▄      ▄▀",
            " ▄████████▄",
            "▀▄      ▄▀",
            "▀▄      ▄▀",
            "  ▀    ▀  ",
        ),
        "I": (
            "▄███████▄",
            "   ▄▀▀▄  ",
            "   ▀▄▄▀  ",
            "   ▄▀▀▄  ",
            "   ▀▄▄▀  ",
            " ▀██████▀",
        ),
        "J": (
            "  ▄██████▄",
            "    ▄▀  ▀▄",
            "    ▀▄  ▄▀",
            "▄   ▄▀▄▄▀ ",
            "▀▄▄▀ ▀▀   ",
            "          ",
        ),
        "K": (
            "▄▄     ▄▄▄",
            "▀▄   ▄▀   ",
            " ▄▄▄▀     ",
            "▀▄  ▀▄    ",
            "▀▄   ▀▄   ",
            "  ▀   ▀   ",
        ),
        "L": (
            "▄▄        ",
            "▀▄        ",
            " ▀▄       ",
            "  ▀▄      ",
            "   ▀▄     ",
            "    ▀████▄",
        ),
        "M": (
            "▄▄▀▀▀▀▀▄▄ ",
            "▀▄  ▄▄  ▀▄",
            " ▀▄▄▀▀▄▄▄▀",
            " ▄▀    ▀▄ ",
            "▀▄      ▄▀",
            "  ▀    ▀  ",
        ),
        "N": (
            "▄▄▀▀▀▄▄   ",
            "▀▄   ▄▀   ",
            " ▀▄▄▄▀    ",
            " ▄▀  ▀▄   ",
            "▀▄    ▀▄  ",
            "  ▀    ▀  ",
        ),
        "O": (
            " ▄██████▄ ",
            "▄▀      ▀▄",
            "▀▄      ▄▀",
            "▀▄      ▄▀",
            " ▀██████▀ ",
            "          ",
        ),
        "P": (
            "▄████████▄ ",
            "▀▄      ▀▄",
            " ▄██████▀ ",
            "▀▄        ",
            " ▀▄       ",
            "   ▀▀     ",
        ),
        "Q": (
            " ▄██████▄ ",
            "▄▀      ▀▄",
            "▀▄  ▄▄  ▄▀",
            "▀▄ ▀▀ ▄▄▀ ",
            " ▀████▀▀▄ ",
            "       ▀▄ ",
        ),
        "R": (
            "▄████████▄ ",
            "▀▄      ▀▄",
            " ▄██████▀ ",
            "▀▄   ▄▀   ",
            "▀▄  ▄▀    ",
            "  ▀▀      ",
        ),
        "S": (
            " ▄███████▄",
            "▄▀       ▀",
            " ▀██████▄ ",
            "        ▀▄",
            "▄       ▄▀",
            " ▀██████▀ ",
        ),
        "T": (
            "▄█████████▄",
            "    ▄▀▀▄   ",
            "    ▀▄▄▀   ",
            "    ▄▀▀▄   ",
            "    ▀▄▄▀   ",
            "      ▀    ",
        ),
        "U": (
            "▄▄      ▄▄",
            "▀▄      ▄▀",
            "▀▄      ▄▀",
            "▀▄      ▄▀",
            " ▀▄▄▄▄▄▄▀ ",
            "          ",
        ),
        "V": (
            "▄▄      ▄▄",
            "▀▄      ▄▀",
            " ▀▄    ▄▀ ",
            "  ▀▄  ▄▀  ",
            "   ▀▄▄▀   ",
            "    ▀▀    ",
        ),
        "W": (
            "▄▄      ▄▄",
            "▀▄      ▄▀",
            "▀▄  ▄▄  ▄▀",
            " ▀▄▄▀▀▄▄▄▀ ",
            " ▄▀    ▀▄ ",
            "▀▄      ▄▀",
        ),
        "X": (
            "▄▄      ▄▄",
            " ▀▄    ▄▀ ",
            "   ▀▄▄▀   ",
            "  ▄▀  ▀▄  ",
            " ▄▀    ▀▄ ",
            "▀▄      ▄▀",
        ),
        "Y": (
            "▄▄      ▄▄",
            " ▀▄    ▄▀ ",
            "   ▀▄▄▀   ",
            "   ▄▀▀▄   ",
            "   ▀▄▄▀   ",
            "     ▀    ",
        ),
        "Z": (
            "▄████████▄",
            "      ▄▀▀ ",
            "    ▄▀▀   ",
            "  ▄▀▀     ",
            "▄▀        ",
            "▀████████▀",
        ),
        "0": (
            " ▄██████▄ ",
            "▄▀  ▄▄  ▀▄",
            "▀▄ ▄▀▀▄ ▄▀",
            "▀▄ ▀▄▄▀ ▄▀",
            " ▀▄    ▄▀ ",
            "  ▀████▀  ",
        ),
        "1": (
            "   ▄▀▄   ",
            "  ▄▀▀▄   ",
            "   ▄▀▄   ",
            "   ▄▀▄   ",
            "  ▄▀ ▀▄  ",
            " ▀▄▄▄▄▄▀ ",
        ),
        "2": (
            " ▄█████▄ ",
            "▄▀     ▀▄",
            "   ▄▄▄▄▀ ",
            " ▄▀      ",
            "▄▀       ",
            "▀███████▀",
        ),
        "3": (
            " ▄█████▄ ",
            "▀▄     ▄▀",
            "   ▀▀▀▄  ",
            "      ▄▀ ",
            "▄▄   ▄▀  ",
            " ▀████▀  ",
        ),
        "4": (
            "▄     ▄▄ ",
            "▀▄   ▄▀  ",
            " ▀▄ ▄▀   ",
            "▄███████▄",
            "     ▄▀  ",
            "    ▀▀   ",
        ),
        "5": (
            "▄███████▄",
            "▀▄       ",
            " ▀█████▄ ",
            "       ▀▄",
            "▄      ▄▀",
            " ▀█████▀ ",
        ),
        "6": (
            " ▄█████▄ ",
            "▄▀       ",
            "▄██████▄ ",
            "▀▄    ▄▀▄",
            " ▀▄  ▄▀  ",
            "  ▀██▀   ",
        ),
        "7": (
            "▄███████▄",
            "       ▄▀",
            "     ▄▀  ",
            "   ▄▀    ",
            " ▄▀      ",
            "▀▀       ",
        ),
        "8": (
            " ▄█████▄ ",
            "▄▀     ▀▄",
            " ▀█████▀ ",
            "▄▀     ▀▄",
            "▀▄     ▄▀",
            " ▀█████▀ ",
        ),
        "9": (
            " ▄█████▄ ",
            "▄▀    ▄▀▄",
            " ▀█████▀▄",
            "       ▄▀",
            "    ▄▄▀  ",
            " ▀██▀    ",
        ),
        " ": (
            "          ",
            "          ",
            "          ",
            "          ",
            "          ",
            "          ",
        ),
        "!": (
            "   ▄▀▄   ",
            "   ▀▄▀   ",
            "   ▄▀▄   ",
            "   ▀▀    ",
            "         ",
            "   ▄▀▄   ",
        ),
        "?": (
            " ▄████▄  ",
            "▀▄    ▄▀ ",
            "   ▄▄▀   ",
            "  ▄▀     ",
            "         ",
            "  ▄▀▄    ",
        ),
        ".": (
            "         ",
            "         ",
            "         ",
            "         ",
            "         ",
            "   ▄▀▄   ",
        ),
        ",": (
            "         ",
            "         ",
            "         ",
            "         ",
            "   ▄▀    ",
            "  ▄▀     ",
        ),
        "-": (
            "         ",
            "         ",
            " ▀█████▀ ",
            "         ",
            "         ",
            "         ",
        ),
        "_": (
            "          ",
            "          ",
            "          ",
            "          ",
            "          ",
            "▀████████▀",
        ),
        ":": (
            "   ▄▀▄   ",
            "   ▀▄▀   ",
            "         ",
            "         ",
            "   ▄▀▄   ",
            "   ▀▄▀   ",
        ),
        ";": (
            "   ▄▀▄   ",
            "   ▀▄▀   ",
            "         ",
            "         ",
            "   ▄▀    ",
            "  ▄▀     ",
        ),
        "'": (
            "   ▄▀    ",
            "  ▄▀     ",
            "         ",
            "         ",
            "         ",
            "         ",
        ),
        '"': (
            "  ▄▀ ▄▀  ",
            " ▄▀ ▄▀   ",
            "         ",
            "         ",
            "         ",
            "         ",
        ),
        "(": (
            "   ▄▀▀   ",
            "  ▄▀     ",
            "  ▀▄     ",
            "  ▄▀     ",
            "  ▀▄     ",
            "   ▀▄▄   ",
        ),
        ")": (
            "   ▀▀▄   ",
            "     ▀▄  ",
            "     ▄▀  ",
            "     ▀▄  ",
            "     ▄▀  ",
            "   ▄▄▀   ",
        ),
        "[": (
            "  ▄████  ",
            "  ▄▀     ",
            "  ▀▄     ",
            "  ▄▀     ",
            "  ▀▄     ",
            "  ▀████  ",
        ),
        "]": (
            "  ████▄  ",
            "     ▀▄  ",
            "     ▄▀  ",
            "     ▀▄  ",
            "     ▄▀  ",
            "  ████▀  ",
        ),
        "{": (
            "   ▄██▀  ",
            "  ▄▀     ",
            " ▄▀      ",
            "  ▀▄     ",
            "   ▄▀    ",
            "  ▀██▄   ",
        ),
        "}": (
            "  ▀██▄   ",
            "     ▀▄  ",
            "      ▀▄ ",
            "     ▄▀  ",
            "    ▀▄   ",
            "   ▄██▀  ",
        ),
        "/": (
            "      ▄▀ ",
            "     ▄▀  ",
            "    ▄▀   ",
            "   ▄▀    ",
            "  ▄▀     ",
            " ▄▀      ",
        ),
        "\\": (
            " ▄▀      ",
            "  ▄▀     ",
            "   ▄▀    ",
            "    ▄▀   ",
            "     ▄▀  ",
            "      ▄▀ ",
        ),
        "|": (
            "   ▄▀▄   ",
            "   ▀▄▀   ",
            "   ▄▀▄   ",
            "   ▀▄▀   ",
            "   ▄▀▄   ",
            "   ▀▄▀   ",
        ),
        "@": (
            " ▄█████▄ ",
            "▄▀ ███ ▀▄",
            "▀▄ █▀█ ▄▀",
            "▀▄ █▀█   ",
            " ▀▄▄▄▄▄▀ ",
            "         ",
        ),
        "#": (
            " ▄▀  ▄▀  ",
            "▀██████▀ ",
            " ▄▀  ▄▀  ",
            "▀██████▀ ",
            " ▄▀  ▄▀  ",
            "         ",
        ),
        "$": (
            " ▄█████▄ ",
            "▄▀ ▄▀    ",
            " ▀████▄  ",
            "    ▀▄ ▀▄",
            "▄      ▄▀",
            " ▀████▀  ",
        ),
        "%": (
            "▄▀    ▄▀ ",
            "   ▄▄▀   ",
            "  ▀▀▄    ",
            " ▄▀  ▄▀  ",
            "▀▄  ▀▄   ",
            "         ",
        ),
        "&": (
            " ▄██▄    ",
            "▀▄  ▀▄   ",
            " ▀██▄▄▀  ",
            "▄▀  ▄▀   ",
            "▀▄▄▀ ▀▄  ",
            "         ",
        ),
        "*": (
            "   ▄▀▄   ",
            " ▄▀▀▀▀▄  ",
            "  ▀███▀  ",
            " ▄▀  ▀▄  ",
            "▀▄    ▄▀ ",
            "         ",
        ),
        "+": (
            "         ",
            "   ▄▀▄   ",
            " ▀█████▀ ",
            "   ▀▄▀   ",
            "         ",
            "         ",
        ),
        "=": (
            "         ",
            "         ",
            " ▀█████▀ ",
            "         ",
            " ▀█████▀ ",
            "         ",
        ),
        "<": (
            "    ▄▀▀  ",
            "  ▄▀     ",
            "▄▀       ",
            "  ▀▄     ",
            "    ▀▄▄  ",
            "         ",
        ),
        ">": (
            "  ▀▀▄    ",
            "     ▀▄  ",
            "       ▀▄",
            "     ▄▀  ",
            "  ▄▄▀    ",
            "         ",
        ),
    }
    
    def __init__(self, style: str = "standard"):
        """
        Initialize the ASCII generator.
        
        Args:
            style: Default style name for density-based rendering
        """
        self.style = get_style(style)
        self._font_height = 6
    
    def set_style(self, style_name: str) -> None:
        """
        Set the current style.
        
        Args:
            style_name: Name of the style to use
        """
        self.style = get_style(style_name)
    
    def text_to_ascii(
        self,
        text: str,
        style: Optional[str] = None,
        color: Optional[str] = None,
        width: int = 80,
    ) -> str:
        """
        Convert text to ASCII art.
        
        Args:
            text: Input text to convert
            style: Style name (uses default if not specified)
            color: ANSI color name for colored output
            width: Maximum width for wrapping
            
        Returns:
            ASCII art string
        """
        if style:
            self.set_style(style)
        
        text = text.upper()
        lines = self._render_text(text)
        
        # Apply color if specified
        if color:
            lines = self._apply_color(lines, color)
        
        return "\n".join(lines)
    
    def _render_text(self, text: str) -> List[str]:
        """
        Render text using the large font.
        
        Args:
            text: Text to render
            
        Returns:
            List of strings representing ASCII art lines
        """
        result = [""] * self._font_height
        
        for char in text:
            if char in self.LARGE_FONT:
                char_lines = self.LARGE_FONT[char]
                for i, line in enumerate(char_lines):
                    if i < len(result):
                        result[i] += line
            else:
                # Unknown character, add space
                for i in range(self._font_height):
                    if i < len(result):
                        result[i] += " " * 10
        
        return result
    
    def _apply_color(self, lines: List[str], color: str) -> List[str]:
        """
        Apply ANSI color to ASCII art lines.
        
        Args:
            lines: ASCII art lines
            color: Color name (red, green, blue, yellow, magenta, cyan, white)
            
        Returns:
            Colored lines
        """
        color_codes = {
            "red": "\033[91m",
            "green": "\033[92m",
            "yellow": "\033[93m",
            "blue": "\033[94m",
            "magenta": "\033[95m",
            "cyan": "\033[96m",
            "white": "\033[97m",
            "black": "\033[90m",
        }
        
        reset = "\033[0m"
        color_code = color_codes.get(color.lower(), "")
        
        if color_code:
            return [f"{color_code}{line}{reset}" for line in lines]
        
        return lines
    
    def banner(
        self,
        text: str,
        char: str = "#",
        padding: int = 2,
        color: Optional[str] = None,
    ) -> str:
        """
        Create a banner-style ASCII art.
        
        Args:
            text: Text for the banner
            char: Border character
            padding: Padding around text
            color: Optional color
            
        Returns:
            Banner ASCII art
        """
        text_len = len(text)
        border_len = text_len + (padding * 2) + 2
        
        top_bottom = char * (border_len + 2)
        middle = char + " " * (border_len) + char
        text_line = char + " " * padding + text + " " * padding + char
        
        lines = [top_bottom] + [middle] * padding + [text_line] + [middle] * padding + [top_bottom]
        
        if color:
            lines = self._apply_color(lines, color)
        
        return "\n".join(lines)
    
    def box(
        self,
        text: str,
        style: str = "single",
        padding: int = 1,
        color: Optional[str] = None,
    ) -> str:
        """
        Create a boxed text ASCII art.
        
        Args:
            text: Text to box
            style: Box style (single, double, rounded)
            padding: Padding inside box
            color: Optional color
            
        Returns:
            Boxed ASCII art
        """
        box_chars = {
            "single": {"tl": "┌", "tr": "┐", "bl": "└", "br": "┘", "h": "─", "v": "│"},
            "double": {"tl": "╔", "tr": "╗", "bl": "╚", "br": "╝", "h": "═", "v": "║"},
            "rounded": {"tl": "╭", "tr": "╮", "bl": "╰", "br": "╯", "h": "─", "v": "│"},
            "heavy": {"tl": "┏", "tr": "┓", "bl": "┗", "br": "┛", "h": "━", "v": "┃"},
        }
        
        chars = box_chars.get(style, box_chars["single"])
        
        lines = text.split("\n")
        max_len = max(len(line) for line in lines)
        
        inner_width = max_len + (padding * 2)
        
        top = chars["tl"] + chars["h"] * inner_width + chars["tr"]
        bottom = chars["bl"] + chars["h"] * inner_width + chars["br"]
        empty = chars["v"] + " " * inner_width + chars["v"]
        
        result = [top]
        result.extend([empty] * padding)
        
        for line in lines:
            padded_line = " " * padding + line.ljust(max_len) + " " * padding
            result.append(chars["v"] + padded_line + chars["v"])
        
        result.extend([empty] * padding)
        result.append(bottom)
        
        if color:
            result = self._apply_color(result, color)
        
        return "\n".join(result)
    
    def gradient_text(
        self,
        text: str,
        start_color: str = "red",
        end_color: str = "blue",
    ) -> str:
        """
        Create gradient-colored text.
        
        Args:
            text: Input text
            start_color: Starting color
            end_color: Ending color
            
        Returns:
            Gradient-colored text
        """
        # Simple gradient implementation using ANSI codes
        colors = [
            "\033[91m",  # Red
            "\033[93m",  # Yellow
            "\033[92m",  # Green
            "\033[96m",  # Cyan
            "\033[94m",  # Blue
            "\033[95m",  # Magenta
        ]
        
        reset = "\033[0m"
        result = []
        
        for i, char in enumerate(text):
            color_idx = int((i / max(len(text) - 1, 1)) * (len(colors) - 1))
            result.append(f"{colors[color_idx]}{char}")
        
        return "".join(result) + reset
    
    def rainbow_text(self, text: str) -> str:
        """
        Create rainbow-colored text.
        
        Args:
            text: Input text
            
        Returns:
            Rainbow-colored text
        """
        return self.gradient_text(text)
    
    def figlet(
        self,
        text: str,
        font: str = "standard",
        color: Optional[str] = None,
    ) -> str:
        """
        Create FIGlet-style ASCII art.
        
        Args:
            text: Input text
            font: Font name (standard, banner, block)
            color: Optional color
            
        Returns:
            FIGlet-style ASCII art
        """
        # Use our large font rendering
        return self.text_to_ascii(text, style=font, color=color)
    
    def get_available_fonts(self) -> List[str]:
        """
        Get list of available fonts.
        
        Returns:
            List of font names
        """
        return ["standard", "banner", "block"]
    
    def get_available_colors(self) -> List[str]:
        """
        Get list of available colors.
        
        Returns:
            List of color names
        """
        return ["red", "green", "blue", "yellow", "magenta", "cyan", "white", "black"]
