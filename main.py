
import customtkinter as ctk
import uuid
import datetime
from sidebar import SidebarPanel
from editor import EditorPanel
from toolbar import ToolbarPanel
from themes import get_theme_config
from storage import save_note, load_all_notes, delete_note, export_note_to_file

# Set appearance mode
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


class NoteApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Modern Note-Taking App")
        self.geometry("1100x700")

        # Application State
        self.current_note_id = None
        self.notes_data = load_all_notes()
        self.current_theme_name = "Modern Light"

        # Layout Configuration
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(1, weight=1)

        # UI Components
        self.sidebar = SidebarPanel(self, on_note_select=self.load_note)
        self.sidebar.grid(row=0, column=0, rowspan=2, sticky="nsew")

        self.toolbar = ToolbarPanel(
            self,
            on_save=self.handle_save,
            on_new=self.handle_new,
            on_theme_change=self.handle_theme_change,
            on_delete=self.handle_delete,
            on_zoom_in=lambda: self.handle_zoom(2),
            on_zoom_out=lambda: self.handle_zoom(-2),
            on_export=self.handle_export
        )
        self.toolbar.grid(row=0, column=1, sticky="ew")

        self.editor = EditorPanel(self)
        self.editor.grid(row=1, column=1, sticky="nsew")

        self.status_bar = ctk.CTkFrame(self, height=25, corner_radius=0)
        self.status_bar.grid(row=2, column=0, columnspan=2, sticky="ew")

        self.status_label = ctk.CTkLabel(
            self.status_bar, text="Ready", font=("Segoe UI", 11))
        self.status_label.pack(side="left", padx=20)

        # Keyboard Shortcuts
        self.bind("<Control-s>", lambda e: self.handle_save())
        self.bind("<Control-n>", lambda e: self.handle_new())
        self.bind("<Control-plus>", lambda e: self.handle_zoom(2))
        # Handle Ctrl + = (which is Ctrl + + on many keyboards)
        self.bind("<Control-equal>", lambda e: self.handle_zoom(2))
        self.bind("<Control-minus>", lambda e: self.handle_zoom(-2))

        # Init
        self.sidebar.update_notes(self.notes_data)
        self.apply_theme(self.current_theme_name)

    def handle_new(self):
        self.current_note_id = None
        self.editor.clear()
        self.status_label.configure(text="New Note Started")

    def handle_save(self):
        data = self.editor.get_data()
        if not data["title"].strip():
            self.status_label.configure(text="Error: Title is required!")
            return

        if not self.current_note_id:
            self.current_note_id = str(uuid.uuid4())

        data["theme"] = self.current_theme_name
        data["heading_font"] = get_theme_config(
            self.current_theme_name)["heading_font"][0]
        data["body_font"] = get_theme_config(
            self.current_theme_name)["body_font"][0]
        data["last_modified"] = datetime.datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S")

        save_note(self.current_note_id, data)
        self.notes_data = load_all_notes()
        self.sidebar.update_notes(self.notes_data)

        self.status_label.configure(
            text=f"Note '{data['title']}' saved successfully.")

    def handle_delete(self):
        if self.current_note_id:
            delete_note(self.current_note_id)
            self.notes_data = load_all_notes()
            self.sidebar.update_notes(self.notes_data)
            self.handle_new()
            self.status_label.configure(text="Note deleted.")
        else:
            self.status_label.configure(text="No note selected to delete.")

    def handle_zoom(self, delta):
        if self.editor.change_font_size(delta):
            self.status_label.configure(
                text=f"Font size: {self.editor.current_font_size}pt")

    def handle_export(self):
        data = self.editor.get_data()
        data["theme"] = self.current_theme_name
        data["last_modified"] = datetime.datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S")

        if export_note_to_file(data):
            self.status_label.configure(text="Note exported successfully.")

    def load_note(self, note_id):
        self.current_note_id = note_id
        note = self.notes_data.get(note_id)
        if note:
            self.editor.set_data(note)
            theme_to_apply = note.get("theme", self.current_theme_name)
            self.toolbar.theme_selector.set(theme_to_apply)
            self.apply_theme(theme_to_apply)
            self.status_label.configure(text=f"Loaded: {note['title']}")

    def handle_theme_change(self, theme_name):
        self.current_theme_name = theme_name
        self.apply_theme(theme_name)

    def apply_theme(self, theme_name):
        config = get_theme_config(theme_name)

        if theme_name in ["Aurora Ink", "Midnight Blue"]:
            ctk.set_appearance_mode("Dark")
        else:
            ctk.set_appearance_mode("Light")

        self.sidebar.update_theme(config)
        self.editor.update_theme(config)
        self.toolbar.update_theme(config)
        self.configure(fg_color=config["editor_bg"])
        self.status_bar.configure(fg_color=config["sidebar_bg"])
        self.status_label.configure(text_color=config["text_color"])


if __name__ == "__main__":
    app = NoteApp()
    app.mainloop()
