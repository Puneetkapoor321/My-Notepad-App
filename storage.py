
import json
import os
from tkinter import filedialog, messagebox

NOTES_FILE = "notes_storage.json"


def save_note(note_id, note_data):
    """
    Saves a note to the JSON storage.
    note_data: {title, heading, content, theme, font}
    """
    notes = load_all_notes()
    notes[note_id] = note_data

    with open(NOTES_FILE, "w") as f:
        json.dump(notes, f, indent=4)


def load_all_notes():
    """Loads all notes from the JSON file."""
    if not os.path.exists(NOTES_FILE):
        return {}

    try:
        with open(NOTES_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, IOError):
        return {}


def delete_note(note_id):
    """Deletes a note by ID."""
    notes = load_all_notes()
    if note_id in notes:
        del notes[note_id]
        with open(NOTES_FILE, "w") as f:
            json.dump(notes, f, indent=4)


def export_note_to_file(note_data):
    """Handles physical file export to user machine."""
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[
            ("Text Files", "*.txt"),
            ("Markdown Files", "*.md"),
            ("JSON Files", "*.json")
        ],
        initialfile=f"{note_data.get('title', 'Untitled')}"
    )

    if not file_path:
        return False

    try:
        extension = os.path.splitext(file_path)[1].lower()

        if extension == ".json":
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(note_data, f, indent=4)
        else:
            # For txt and md, create a clean structured layout
            content = [
                f"# {note_data.get('title', 'Untitled')}",
                f"## {note_data.get('heading', '')}",
                "-" * 20,
                note_data.get("content", ""),
                "-" * 20,
                "METADATA",
                f"Theme: {note_data.get('theme', 'N/A')}",
                f"Last Modified: {note_data.get('last_modified', 'N/A')}"
            ]
            with open(file_path, "w", encoding="utf-8") as f:
                f.write("\n\n".join(content))

        messagebox.showinfo(
            "Success", f"Note exported successfully to: {os.path.basename(file_path)}")
        return True
    except Exception as e:
        messagebox.showerror(
            "Export Error", f"Failed to export note: {str(e)}")
        return False
