
import customtkinter as ctk


class EditorPanel(ctk.CTkFrame):
    def __init__(self, parent, **kwargs):
        super().__init__(parent, fg_color="transparent", **kwargs)

        self.current_font_size = 14
        self.current_config = None
        self.textbox_placeholder = "Write your thoughts in the notes section..."
        self.is_placeholder_active = True

        # Title Input
        self.title_input = ctk.CTkEntry(
            self,
            placeholder_text="Note Title",
            font=("Segoe UI", 24, "bold"),
            height=50,
            border_width=0,
            fg_color="transparent"
        )
        self.title_input.pack(fill="x", padx=30, pady=(30, 0))

        # Heading Input
        self.heading_input = ctk.CTkEntry(
            self,
            placeholder_text="Heading or Subtitle",
            font=("Segoe UI", 16),
            height=40,
            border_width=0,
            fg_color="transparent"
        )
        self.heading_input.pack(fill="x", padx=30, pady=(5, 10))

        # Main Text Area
        self.text_area = ctk.CTkTextbox(
            self,
            font=("Segoe UI", 13),
            undo=True,
            wrap="word",
            border_width=0,
            fg_color="transparent"
        )
        self.text_area.pack(expand=True, fill="both", padx=25, pady=10)

        # Initialize Textbox Placeholder
        self.show_placeholder()

        # Bindings for Textbox Placeholder
        self.text_area.bind("<FocusIn>", self.on_textbox_focus_in)
        self.text_area.bind("<FocusOut>", self.on_textbox_focus_out)

    def show_placeholder(self):
        self.is_placeholder_active = True
        self.text_area.insert("1.0", self.textbox_placeholder)
        if self.current_config:
            self.text_area.configure(text_color=self.get_placeholder_color())
        else:
            self.text_area.configure(text_color="gray")

    def hide_placeholder(self):
        self.is_placeholder_active = False
        self.text_area.delete("1.0", "end")
        if self.current_config:
            self.text_area.configure(
                text_color=self.current_config["text_color"])

    def on_textbox_focus_in(self, event):
        if self.is_placeholder_active:
            self.hide_placeholder()

    def on_textbox_focus_out(self, event):
        content = self.text_area.get("1.0", "end-1c").strip()
        if not content:
            self.show_placeholder()

    def get_placeholder_color(self):
        # Aesthetic placeholder color based on theme
        if self.current_config:
            # If it's a dark theme (Aurora/Midnight), use a lighter gray, else a darker gray
            is_dark = self.current_config.get("editor_bg", "#ffffff").lower() in [
                "#0f0c29", "#0f172a"]
            return "#64748b" if is_dark else "#94a3b8"
        return "gray"

    def clear(self):
        self.title_input.delete(0, "end")
        self.heading_input.delete(0, "end")
        self.text_area.delete("1.0", "end")
        self.show_placeholder()

    def get_data(self):
        content = "" if self.is_placeholder_active else self.text_area.get(
            "1.0", "end-1c")
        return {
            "title": self.title_input.get(),
            "heading": self.heading_input.get(),
            "content": content,
            "font_size": self.current_font_size
        }

    def set_data(self, data):
        self.title_input.delete(0, "end")
        self.title_input.insert(0, data.get("title", ""))

        self.heading_input.delete(0, "end")
        self.heading_input.insert(0, data.get("heading", ""))

        self.text_area.delete("1.0", "end")
        content = data.get("content", "")
        if content:
            self.is_placeholder_active = False
            self.text_area.insert("1.0", content)
            if self.current_config:
                self.text_area.configure(
                    text_color=self.current_config["text_color"])
        else:
            self.show_placeholder()

        self.current_font_size = data.get("font_size", 14)
        if self.current_config:
            self.update_theme(self.current_config)

    def change_font_size(self, delta):
        new_size = self.current_font_size + delta
        if 8 <= new_size <= 72:
            self.current_font_size = new_size
            if self.current_config:
                self.update_theme(self.current_config)
            return True
        return False

    def update_theme(self, config):
        self.current_config = config
        h_font = config["heading_font"]
        b_font = config["body_font"]

        scale = self.current_font_size / 14.0
        title_size = int(24 * scale)
        heading_size = int(16 * scale)

        p_color = self.get_placeholder_color()

        self.title_input.configure(
            font=(h_font[0], title_size, "bold"),
            text_color=config["text_color"],
            placeholder_text_color=p_color
        )
        self.heading_input.configure(
            font=(h_font[0], heading_size),
            text_color=config["text_color"],
            placeholder_text_color=p_color
        )

        self.text_area.configure(
            font=(b_font[0], self.current_font_size),
            fg_color="transparent"
        )

        if self.is_placeholder_active:
            self.text_area.configure(text_color=p_color)
        else:
            self.text_area.configure(text_color=config["text_color"])

        self.configure(fg_color=config["editor_bg"])
