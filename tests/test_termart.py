"""
Unit tests for TermArt.
"""

import pytest
from termart import ASCIIGenerator, ImageToASCII
from termart.styles import get_style, list_styles, Style


class TestASCIIGenerator:
    """Tests for ASCIIGenerator class."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.generator = ASCIIGenerator()
    
    def test_text_to_ascii_basic(self):
        """Test basic text to ASCII conversion."""
        result = self.generator.text_to_ascii("A")
        assert isinstance(result, str)
        assert len(result) > 0
    
    def test_text_to_ascii_with_style(self):
        """Test text conversion with different styles."""
        result = self.generator.text_to_ascii("ABC", style="block")
        assert isinstance(result, str)
    
    def test_text_to_ascii_with_color(self):
        """Test text conversion with color."""
        result = self.generator.text_to_ascii("Test", color="red")
        assert "\033[" in result  # Contains ANSI code
    
    def test_banner(self):
        """Test banner generation."""
        result = self.generator.banner("Hello")
        assert "#" in result
        assert "Hello" in result
    
    def test_banner_custom_char(self):
        """Test banner with custom character."""
        result = self.generator.banner("Test", char="*")
        assert "*" in result
    
    def test_box(self):
        """Test box generation."""
        result = self.generator.box("Hello")
        assert "Hello" in result
        assert "┌" in result or "╔" in result  # Box corners
    
    def test_box_styles(self):
        """Test different box styles."""
        for style in ["single", "double", "rounded", "heavy"]:
            result = self.generator.box("Test", style=style)
            assert "Test" in result
    
    def test_rainbow_text(self):
        """Test rainbow text generation."""
        result = self.generator.rainbow_text("Hello")
        assert "\033[" in result  # Contains ANSI codes
    
    def test_gradient_text(self):
        """Test gradient text generation."""
        result = self.generator.gradient_text("Test")
        assert "\033[" in result
    
    def test_get_available_fonts(self):
        """Test getting available fonts."""
        fonts = self.generator.get_available_fonts()
        assert isinstance(fonts, list)
        assert len(fonts) > 0
    
    def test_get_available_colors(self):
        """Test getting available colors."""
        colors = self.generator.get_available_colors()
        assert isinstance(colors, list)
        assert "red" in colors
        assert "blue" in colors


class TestStyles:
    """Tests for style management."""
    
    def test_get_style(self):
        """Test getting a style by name."""
        style = get_style("block")
        assert isinstance(style, Style)
        assert style.name == "Block"
    
    def test_get_style_invalid(self):
        """Test getting an invalid style."""
        with pytest.raises(ValueError):
            get_style("nonexistent")
    
    def test_list_styles(self):
        """Test listing all styles."""
        styles = list_styles()
        assert isinstance(styles, list)
        assert len(styles) > 0
        assert "standard" in styles
        assert "block" in styles
    
    def test_style_density_char(self):
        """Test getting density character."""
        style = get_style("gradient")
        
        char_light = style.get_density_char(0.0)
        char_dark = style.get_density_char(1.0)
        
        assert char_light != char_dark
    
    def test_style_density_char_clamping(self):
        """Test density char clamping for out-of-range values."""
        style = get_style("standard")
        
        # Should not raise
        char = style.get_density_char(-0.5)
        assert isinstance(char, str)
        
        char = style.get_density_char(1.5)
        assert isinstance(char, str)


class TestImageToASCII:
    """Tests for ImageToASCII class."""
    
    def test_supported_formats(self):
        """Test getting supported image formats."""
        formats = ImageToASCII.get_supported_formats()
        assert ".png" in formats
        assert ".jpg" in formats
    
    def test_is_supported(self):
        """Test checking if format is supported."""
        assert ImageToASCII.is_supported("test.png")
        assert ImageToASCII.is_supported("test.jpg")
        assert not ImageToASCII.is_supported("test.xyz")
    
    def test_convert_nonexistent_file(self):
        """Test converting a nonexistent file."""
        converter = ImageToASCII()
        with pytest.raises(FileNotFoundError):
            converter.convert("nonexistent_image.png")


class TestCLI:
    """Tests for CLI functionality."""
    
    def test_cli_import(self):
        """Test CLI module can be imported."""
        from termart.cli import main
        assert callable(main)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
