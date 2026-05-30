"""
TermArt CLI - Command-line interface for ASCII art generation.
"""

import click
from typing import Optional
import pyperclip
import sys

from termart import ASCIIGenerator, ImageToASCII
from termart.styles import list_styles, get_style_info


@click.group(invoke_without_command=True)
@click.option("--version", "-v", is_flag=True, help="Show version information")
@click.pass_context
def main(ctx: click.Context, version: bool) -> None:
    """🎨 TermArt - Terminal ASCII Art Generator
    
    Convert text and images to beautiful ASCII art with multiple styles.
    
    Examples:
        termart text "Hello World"
        termart image photo.png --width 80
        termart banner "Welcome" --char "#"
        termart styles
    """
    if version:
        from termart import __version__
        click.echo(f"TermArt version {__version__}")
        return
    
    if ctx.invoked_subcommand is None:
        click.echo(ctx.get_help())


@main.command()
@click.argument("text")
@click.option("--style", "-s", default="standard", help="ASCII art style")
@click.option("--color", "-c", default=None, help="Text color (red, green, blue, etc.)")
@click.option("--copy", is_flag=True, help="Copy output to clipboard")
@click.option("--output", "-o", default=None, help="Output file path")
def text(text: str, style: str, color: Optional[str], copy: bool, output: Optional[str]) -> None:
    """Convert text to ASCII art.
    
    TEXT is the text to convert to ASCII art.
    """
    generator = ASCIIGenerator()
    
    try:
        result = generator.text_to_ascii(text, style=style, color=color)
        
        click.echo(result)
        
        if copy:
            # Remove ANSI codes for clipboard
            import re
            clean_result = re.sub(r'\033\[[0-9;]*m', '', result)
            pyperclip.copy(clean_result)
            click.echo("\n✓ Copied to clipboard!")
        
        if output:
            with open(output, "w", encoding="utf-8") as f:
                import re
                clean_result = re.sub(r'\033\[[0-9;]*m', '', result)
                f.write(clean_result)
            click.echo(f"\n✓ Saved to {output}")
            
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@main.command()
@click.argument("image_path", type=click.Path(exists=True))
@click.option("--width", "-w", default=100, help="Output width in characters")
@click.option("--style", "-s", default="gradient", help="ASCII art style")
@click.option("--colored", is_flag=True, help="Output colored ASCII art")
@click.option("--invert", is_flag=True, help="Invert brightness (for light backgrounds)")
@click.option("--copy", is_flag=True, help="Copy output to clipboard")
@click.option("--output", "-o", default=None, help="Output file path")
def image(
    image_path: str,
    width: int,
    style: str,
    colored: bool,
    invert: bool,
    copy: bool,
    output: Optional[str],
) -> None:
    """Convert an image to ASCII art.
    
    IMAGE_PATH is the path to the image file.
    """
    converter = ImageToASCII(style=style, width=width, invert=invert)
    
    try:
        result = converter.convert(image_path, output_width=width, colored=colored)
        
        click.echo(result)
        
        if copy:
            import re
            clean_result = re.sub(r'\033\[[0-9;]*m', '', result)
            pyperclip.copy(clean_result)
            click.echo("\n✓ Copied to clipboard!")
        
        if output:
            with open(output, "w", encoding="utf-8") as f:
                import re
                clean_result = re.sub(r'\033\[[0-9;]*m', '', result)
                f.write(clean_result)
            click.echo(f"\n✓ Saved to {output}")
            
    except FileNotFoundError:
        click.echo(f"Error: Image not found: {image_path}", err=True)
        sys.exit(1)
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@main.command()
@click.argument("text")
@click.option("--char", "-c", default="#", help="Border character")
@click.option("--padding", "-p", default=2, help="Padding around text")
@click.option("--color", default=None, help="Text color")
@click.option("--copy", is_flag=True, help="Copy output to clipboard")
def banner(text: str, char: str, padding: int, color: Optional[str], copy: bool) -> None:
    """Create a banner-style ASCII art.
    
    TEXT is the text to display in the banner.
    """
    generator = ASCIIGenerator()
    
    try:
        result = generator.banner(text, char=char, padding=padding, color=color)
        
        click.echo(result)
        
        if copy:
            import re
            clean_result = re.sub(r'\033\[[0-9;]*m', '', result)
            pyperclip.copy(clean_result)
            click.echo("\n✓ Copied to clipboard!")
            
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@main.command()
@click.argument("text")
@click.option("--style", "-s", default="single", help="Box style (single, double, rounded, heavy)")
@click.option("--padding", "-p", default=1, help="Padding inside box")
@click.option("--color", "-c", default=None, help="Box color")
@click.option("--copy", is_flag=True, help="Copy output to clipboard")
def box(text: str, style: str, padding: int, color: Optional[str], copy: bool) -> None:
    """Create a boxed text ASCII art.
    
    TEXT is the text to put in a box.
    """
    generator = ASCIIGenerator()
    
    try:
        result = generator.box(text, style=style, padding=padding, color=color)
        
        click.echo(result)
        
        if copy:
            import re
            clean_result = re.sub(r'\033\[[0-9;]*m', '', result)
            pyperclip.copy(clean_result)
            click.echo("\n✓ Copied to clipboard!")
            
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@main.command()
@click.argument("text")
@click.option("--copy", is_flag=True, help="Copy output to clipboard")
def rainbow(text: str, copy: bool) -> None:
    """Create rainbow-colored text.
    
    TEXT is the text to colorize with rainbow colors.
    """
    generator = ASCIIGenerator()
    
    try:
        result = generator.rainbow_text(text)
        
        click.echo(result)
        
        if copy:
            import re
            clean_result = re.sub(r'\033\[[0-9;]*m', '', result)
            pyperclip.copy(clean_result)
            click.echo("\n✓ Copied to clipboard!")
            
    except Exception as e:
        click.echo(f"Error: {e}", err=True)
        sys.exit(1)


@main.command("styles")
def list_styles_cmd() -> None:
    """List all available ASCII art styles."""
    styles = list_styles()
    
    click.echo("🎨 Available Styles:\n")
    
    for style_name in styles:
        info = get_style_info(style_name)
        click.echo(info)
    
    click.echo("\n💡 Usage: termart text \"Hello\" --style <style_name>")


@main.command("colors")
def list_colors_cmd() -> None:
    """List all available colors."""
    generator = ASCIIGenerator()
    colors = generator.get_available_colors()
    
    click.echo("🎨 Available Colors:\n")
    
    for color in colors:
        # Show color example
        click.echo(f"  • {color}")
    
    click.echo("\n💡 Usage: termart text \"Hello\" --color <color_name>")


@main.command("fonts")
def list_fonts_cmd() -> None:
    """List all available fonts."""
    generator = ASCIIGenerator()
    fonts = generator.get_available_fonts()
    
    click.echo("🎨 Available Fonts:\n")
    
    for font in fonts:
        click.echo(f"  • {font}")
    
    click.echo("\n💡 Usage: termart text \"Hello\" --style <font_name>")


if __name__ == "__main__":
    main()
