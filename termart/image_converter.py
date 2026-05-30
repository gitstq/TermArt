"""
Image to ASCII Converter - Convert images to ASCII art.
"""

from typing import List, Optional, Tuple
from PIL import Image
import os

from termart.styles import Style, get_style


class ImageToASCII:
    """
    Convert images to ASCII art using character density mapping.
    """
    
    def __init__(
        self,
        style: str = "gradient",
        width: int = 100,
        preserve_aspect: bool = True,
        invert: bool = False,
    ):
        """
        Initialize the image converter.
        
        Args:
            style: Style name for character mapping
            width: Output width in characters
            preserve_aspect: Whether to preserve aspect ratio
            invert: Invert brightness (for light backgrounds)
        """
        self.style = get_style(style)
        self.width = width
        self.preserve_aspect = preserve_aspect
        self.invert = invert
        self._char_aspect = 2.0  # Character aspect ratio (height/width)
    
    def convert(
        self,
        image_path: str,
        output_width: Optional[int] = None,
        colored: bool = False,
    ) -> str:
        """
        Convert an image file to ASCII art.
        
        Args:
            image_path: Path to the image file
            output_width: Override default width
            colored: Whether to output colored ASCII
            
        Returns:
            ASCII art string
            
        Raises:
            FileNotFoundError: If image file doesn't exist
            ValueError: If image cannot be processed
        """
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"Image not found: {image_path}")
        
        try:
            image = Image.open(image_path)
        except Exception as e:
            raise ValueError(f"Cannot open image: {e}")
        
        return self._process_image(image, output_width, colored)
    
    def convert_bytes(
        self,
        image_bytes: bytes,
        output_width: Optional[int] = None,
        colored: bool = False,
    ) -> str:
        """
        Convert image bytes to ASCII art.
        
        Args:
            image_bytes: Image data as bytes
            output_width: Override default width
            colored: Whether to output colored ASCII
            
        Returns:
            ASCII art string
        """
        from io import BytesIO
        
        try:
            image = Image.open(BytesIO(image_bytes))
        except Exception as e:
            raise ValueError(f"Cannot process image bytes: {e}")
        
        return self._process_image(image, output_width, colored)
    
    def _process_image(
        self,
        image: Image.Image,
        output_width: Optional[int],
        colored: bool,
    ) -> str:
        """
        Process a PIL Image to ASCII art.
        
        Args:
            image: PIL Image object
            output_width: Override default width
            colored: Whether to output colored ASCII
            
        Returns:
            ASCII art string
        """
        width = output_width or self.width
        
        # Resize image
        image = self._resize_image(image, width)
        
        # Convert to grayscale
        if colored:
            # Keep color information
            rgb_image = image.convert("RGB")
            gray_image = image.convert("L")
        else:
            gray_image = image.convert("L")
            rgb_image = None
        
        # Generate ASCII art
        if colored and rgb_image:
            return self._generate_colored_ascii(gray_image, rgb_image)
        else:
            return self._generate_ascii(gray_image)
    
    def _resize_image(self, image: Image.Image, width: int) -> Image.Image:
        """
        Resize image to target width while preserving aspect ratio.
        
        Args:
            image: PIL Image object
            width: Target width in characters
            
        Returns:
            Resized PIL Image
        """
        original_width, original_height = image.size
        
        if self.preserve_aspect:
            # Account for character aspect ratio
            aspect_ratio = original_height / original_width
            height = int(width * aspect_ratio * self._char_aspect)
        else:
            height = int(original_height * width / original_width)
        
        return image.resize((width, height), Image.Resampling.LANCZOS)
    
    def _generate_ascii(self, gray_image: Image.Image) -> str:
        """
        Generate ASCII art from grayscale image.
        
        Args:
            gray_image: Grayscale PIL Image
            
        Returns:
            ASCII art string
        """
        width, height = gray_image.size
        pixels = gray_image.getdata()
        
        lines = []
        for y in range(height):
            line = []
            for x in range(width):
                pixel = pixels[y * width + x]
                # Normalize to 0-1 range
                brightness = pixel / 255.0
                
                if self.invert:
                    brightness = 1.0 - brightness
                
                char = self.style.get_density_char(brightness)
                line.append(char)
            
            lines.append("".join(line))
        
        return "\n".join(lines)
    
    def _generate_colored_ascii(
        self,
        gray_image: Image.Image,
        rgb_image: Image.Image,
    ) -> str:
        """
        Generate colored ASCII art from images.
        
        Args:
            gray_image: Grayscale PIL Image for brightness
            rgb_image: RGB PIL Image for color
            
        Returns:
            Colored ASCII art string with ANSI codes
        """
        width, height = gray_image.size
        gray_pixels = gray_image.getdata()
        rgb_pixels = rgb_image.getdata()
        
        lines = []
        for y in range(height):
            line = []
            for x in range(width):
                gray_idx = y * width + x
                brightness = gray_pixels[gray_idx] / 255.0
                
                if self.invert:
                    brightness = 1.0 - brightness
                
                char = self.style.get_density_char(brightness)
                
                # Get color
                r, g, b = rgb_pixels[gray_idx]
                color_code = self._rgb_to_ansi(r, g, b)
                
                line.append(f"{color_code}{char}\033[0m")
            
            lines.append("".join(line))
        
        return "\n".join(lines)
    
    def _rgb_to_ansi(self, r: int, g: int, b: int) -> str:
        """
        Convert RGB values to ANSI 256-color code.
        
        Args:
            r: Red value (0-255)
            g: Green value (0-255)
            b: Blue value (0-255)
            
        Returns:
            ANSI color code string
        """
        # Convert to 256-color palette
        if r == g == b:
            # Grayscale
            if r < 8:
                code = 16
            elif r > 248:
                code = 231
            else:
                code = int(((r - 8) / 247) * 24) + 232
        else:
            # Color
            code = 16 + (36 * (r // 51)) + (6 * (g // 51)) + (b // 51)
        
        return f"\033[38;5;{code}m"
    
    def set_style(self, style_name: str) -> None:
        """
        Set the character style.
        
        Args:
            style_name: Name of the style
        """
        self.style = get_style(style_name)
    
    def set_width(self, width: int) -> None:
        """
        Set the output width.
        
        Args:
            width: Width in characters
        """
        self.width = width
    
    def set_invert(self, invert: bool) -> None:
        """
        Set inversion mode.
        
        Args:
            invert: Whether to invert brightness
        """
        self.invert = invert
    
    @staticmethod
    def get_supported_formats() -> List[str]:
        """
        Get list of supported image formats.
        
        Returns:
            List of file extensions
        """
        return [".png", ".jpg", ".jpeg", ".gif", ".bmp", ".webp", ".tiff", ".ppm"]
    
    @staticmethod
    def is_supported(image_path: str) -> bool:
        """
        Check if an image format is supported.
        
        Args:
            image_path: Path to the image file
            
        Returns:
            True if format is supported
        """
        ext = os.path.splitext(image_path)[1].lower()
        return ext in ImageToASCII.get_supported_formats()
