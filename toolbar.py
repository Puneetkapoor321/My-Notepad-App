
import customtkinter as ctk
from themes import get_theme_names


class ToolbarPanel(ctk.CTkFrame):
    def __init__(self, parent, **kwargs):
        # Extract custom callbacks
        self.on_save = kwargs.pop("on_save", None)
        self.on_new = kwargs.pop("on_new", None)
        self.on_theme_change = kwargs.pop("on_theme_change", None)
        self.on_delete = kwargs.pop("on_delete", None)
        self.on_zoom_in = kwargs.pop("on_zoom_in", None)
        self.on_zoom_out = kwargs.pop("on_zoom_out", None)
        self.on_export = kwargs.pop("on_export", None)

        super().__init__(parent, height=60, corner_radius=0, **kwargs)

        # Left side: Control buttons
        self.new_btn = ctk.CTkButton(
            self, text="New Note", width=90,
            command=self.on_new, fg_color="#10b981", hover_color="#059669"
        )
        self.new_btn.pack(side="left", padx=(10, 5), pady=10)

        self.save_btn = ctk.CTkButton(
            self, text="Save", width=80,
            command=self.on_save, fg_color="#3b82f6", hover_color="#2563eb"
        )
        self.save_btn.pack(side="left", padx=5, pady=10)

        self.export_btn = ctk.CTkButton(
            self, text="Export", width=80,
            command=self.on_export, fg_color="#6366f1", hover_color="#4f46e5"
        )
        self.export_btn.pack(side="left", padx=5, pady=10)

        self.delete_btn = ctk.CTkButton(
            self, text="Delete", width=80,
            command=self.on_delete, fg_color="#ef4444", hover_color="#b91c1c"
        )
        self.delete_btn.pack(side="left", padx=5, pady=10)

        # Center/Right: Zoom Controls
        self.zoom_out_btn = ctk.CTkButton(
            self, text="A-", width=40, height=30,
            command=self.on_zoom_out, fg_color="#64748b", hover_color="#475569"
        )
        self.zoom_out_btn.pack(side="left", padx=(20, 2), pady=10)

        self.zoom_in_btn = ctk.CTkButton(
            self, text="A+", width=40, height=30,
            command=self.on_zoom_in, fg_color="#64748b", hover_color="#475569"
        )
        self.zoom_in_btn.pack(side="left", padx=2, pady=10)

        # Right side: Theme selector
        self.theme_label = ctk.CTkLabel(
            self, text="Theme:", font=("Segoe UI", 12))
        self.theme_label.pack(side="left", padx=(20, 5))

        self.theme_selector = ctk.CTkOptionMenu(
            self,
            values=get_theme_names(),
            command=self.on_theme_change,
            width=140,
            dynamic_resizing=False,
            fg_color="#334155",
            button_color="#475569"
        )
        self.theme_selector.pack(side="left", padx=10, pady=10)
        self.theme_selector.set("Modern Light")

    def update_theme(self, config):
        self.configure(fg_color=config["toolbar_bg"])
        self.theme_label.configure(text_color=config["text_color"])

        # Update theme selector
        self.theme_selector.configure(
            fg_color=config["button_bg"],
            button_color=config["button_bg"],
            button_hover_color=config["accent_color"],
            text_color=config["text_color"]
        )

        # Update specific style for text on buttons
        for btn in [self.new_btn, self.save_btn, self.export_btn, self.delete_btn, self.zoom_in_btn, self.zoom_out_btn]:
            btn.configure(text_color=config["text_color"])
