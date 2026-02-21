
import customtkinter as ctk


class SidebarPanel(ctk.CTkFrame):
    def __init__(self, parent, on_note_select, **kwargs):
        super().__init__(parent, width=250, corner_radius=0, **kwargs)
        self.on_note_select = on_note_select

        self.label = ctk.CTkLabel(
            self,
            text="MY NOTES",
            font=("Segoe UI", 18, "bold"),
            anchor="w"
        )
        self.label.pack(fill="x", padx=25, pady=(35, 15))

        self.scroll_container = ctk.CTkScrollableFrame(
            self,
            fg_color="transparent",
            corner_radius=0
        )
        self.scroll_container.pack(expand=True, fill="both", padx=5, pady=0)

        self.note_buttons = {}

    def update_notes(self, notes_data):
        # Clear existing buttons
        for btn in self.note_buttons.values():
            btn.destroy()
        self.note_buttons.clear()

        for note_id, note in notes_data.items():
            title = note.get("title", "Untitled Note")
            btn = ctk.CTkButton(
                self.scroll_container,
                text=title,
                anchor="w",
                fg_color="transparent",
                text_color=("gray10", "gray90"),
                hover_color=("gray70", "gray30"),
                height=40,
                command=lambda nid=note_id: self.on_note_select(nid)
            )
            btn.pack(fill="x", padx=10, pady=2)
            self.note_buttons[note_id] = btn

    def update_theme(self, config):
        h_font = config["heading_font"]
        self.configure(fg_color=config["sidebar_bg"])
        self.label.configure(
            text_color=config["accent_color"],
            font=(h_font[0], 18, "bold")
        )
        for btn in self.note_buttons.values():
            btn.configure(
                text_color=config["text_color"],
                hover_color=config["button_bg"],
                font=(config["body_font"][0], 13)
            )
