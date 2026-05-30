"""
TermArt TUI - Interactive Terminal User Interface for ASCII art generation.
"""

from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal, Vertical
from textual.widgets import (
    Header,
    Footer,
    Static,
    Input,
    Button,
    Select,
    TextArea,
    Label,
)
from textual.screen import Screen
from textual.reactive import reactive
from textual import events
from rich.text import Text
from rich.style import Style

from termart import ASCIIGenerator, ImageToASCII
from termart.styles import list_styles


class ASCIIPreview(Static):
    """Widget to display ASCII art preview."""
    
    content = reactive("")
    
    def watch_content(self, content: str) -> None:
        """Update displayed content when content changes."""
        self.update(content)
    
    def on_mount(self) -> None:
        """Initialize the widget."""
        self.update("Type something to see the ASCII art preview...")


class TermArtApp(App):
    """TermArt TUI Application."""
    
    CSS = """
    Screen {
        background: $surface;
    }
    
    .main-container {
        layout: grid;
        grid-size: 2;
        grid-columns: 1fr 2fr;
        grid-rows: 1fr;
        margin: 1;
        gap: 1;
    }
    
    .controls {
        background: $panel;
        padding: 1;
        border: solid $primary;
    }
    
    .preview {
        background: $panel;
        padding: 1;
        border: solid $primary;
        overflow: auto;
    }
    
    .title {
        text-align: center;
        text-style: bold;
        color: $primary;
        margin-bottom: 1;
    }
    
    Input, Select {
        margin-bottom: 1;
    }
    
    Button {
        margin-top: 1;
    }
    
    .preview-area {
        height: 100%;
        overflow: auto;
    }
    
    Label {
        margin-bottom: 0;
    }
    """
    
    BINDINGS = [
        ("ctrl+q", "quit", "Quit"),
        ("ctrl+c", "copy", "Copy"),
        ("ctrl+s", "save", "Save"),
        ("ctrl+h", "help", "Help"),
    ]
    
    TITLE = "🎨 TermArt - ASCII Art Generator"
    
    def compose(self) -> ComposeResult:
        """Compose the UI."""
        yield Header()
        yield Container(
            Vertical(
                Label("📝 Input Text", classes="title"),
                Input(placeholder="Enter text to convert...", id="text-input"),
                
                Label("🎨 Style"),
                Select(
                    [(s, s) for s in list_styles()],
                    id="style-select",
                    value="standard",
                ),
                
                Label("🌈 Color"),
                Select(
                    [
                        ("None", None),
                        ("Red", "red"),
                        ("Green", "green"),
                        ("Blue", "blue"),
                        ("Yellow", "yellow"),
                        ("Magenta", "magenta"),
                        ("Cyan", "cyan"),
                        ("White", "white"),
                    ],
                    id="color-select",
                    value=None,
                ),
                
                Horizontal(
                    Button("📋 Copy", id="copy-btn", variant="primary"),
                    Button("💾 Save", id="save-btn", variant="success"),
                    classes="button-row",
                ),
                
                Horizontal(
                    Button("📦 Box", id="box-btn"),
                    Button("🎌 Banner", id="banner-btn"),
                    Button("🌈 Rainbow", id="rainbow-btn"),
                    classes="button-row",
                ),
                
                classes="controls",
            ),
            Vertical(
                Label("👁️ Preview", classes="title"),
                Static("", id="preview", classes="preview-area"),
                classes="preview",
            ),
            classes="main-container",
        )
        yield Footer()
    
    def __init__(self) -> None:
        """Initialize the app."""
        super().__init__()
        self.generator = ASCIIGenerator()
        self.current_mode = "text"
    
    def on_input_changed(self, event: Input.Changed) -> None:
        """Handle input changes."""
        if event.input.id == "text-input":
            self.update_preview(event.value)
    
    def on_select_changed(self, event: Select.Changed) -> None:
        """Handle select changes."""
        self.update_preview()
    
    def on_button_pressed(self, event: Button.Pressed) -> None:
        """Handle button presses."""
        button_id = event.button.id
        
        if button_id == "copy-btn":
            self.action_copy()
        elif button_id == "save-btn":
            self.action_save()
        elif button_id == "box-btn":
            self.current_mode = "box"
            self.update_preview()
        elif button_id == "banner-btn":
            self.current_mode = "banner"
            self.update_preview()
        elif button_id == "rainbow-btn":
            self.current_mode = "rainbow"
            self.update_preview()
    
    def update_preview(self, text: str = None) -> None:
        """Update the ASCII art preview."""
        if text is None:
            text_input = self.query_one("#text-input", Input)
            text = text_input.value
        
        if not text:
            self.query_one("#preview", Static).update(
                "Type something to see the ASCII art preview..."
            )
            return
        
        style_select = self.query_one("#style-select", Select)
        color_select = self.query_one("#color-select", Select)
        
        style = style_select.value or "standard"
        color = color_select.value
        
        try:
            if self.current_mode == "box":
                result = self.generator.box(text, color=color)
            elif self.current_mode == "banner":
                result = self.generator.banner(text, color=color)
            elif self.current_mode == "rainbow":
                result = self.generator.rainbow_text(text)
            else:
                result = self.generator.text_to_ascii(text, style=style, color=color)
            
            self.query_one("#preview", Static).update(result)
        except Exception as e:
            self.query_one("#preview", Static).update(f"Error: {e}")
    
    def action_copy(self) -> None:
        """Copy the current ASCII art to clipboard."""
        import pyperclip
        import re
        
        preview = self.query_one("#preview", Static)
        content = str(preview.renderable) if preview.renderable else ""
        
        # Remove ANSI codes
        clean_content = re.sub(r'\033\[[0-9;]*m', '', content)
        
        try:
            pyperclip.copy(clean_content)
            self.notify("✓ Copied to clipboard!", title="Success")
        except Exception:
            self.notify("Failed to copy to clipboard", title="Error", severity="error")
    
    def action_save(self) -> None:
        """Save the current ASCII art to a file."""
        import re
        from datetime import datetime
        
        preview = self.query_one("#preview", Static)
        content = str(preview.renderable) if preview.renderable else ""
        
        # Remove ANSI codes
        clean_content = re.sub(r'\033\[[0-9;]*m', '', content)
        
        if not clean_content or clean_content.startswith("Type something"):
            self.notify("No content to save", title="Warning", severity="warning")
            return
        
        filename = f"ascii_art_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        
        try:
            with open(filename, "w", encoding="utf-8") as f:
                f.write(clean_content)
            self.notify(f"✓ Saved to {filename}", title="Success")
        except Exception as e:
            self.notify(f"Failed to save: {e}", title="Error", severity="error")
    
    def action_help(self) -> None:
        """Show help screen."""
        self.notify(
            "Press Ctrl+Q to quit, Ctrl+C to copy, Ctrl+S to save",
            title="Help",
        )


def run_tui() -> None:
    """Run the TUI application."""
    app = TermArtApp()
    app.run()


if __name__ == "__main__":
    run_tui()
