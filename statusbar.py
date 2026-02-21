import tkinter as tk


def create_status_bar(root, text_widget):
    status = tk.Label(
        root,
        text="Words: 0 | Characters: 0",
        anchor="e",
        bg="#202020",
        fg="white",
        padx=10
    )
    status.pack(fill=tk.X, side=tk.BOTTOM)

    def update_status(event=None):
        content = text_widget.get(1.0, tk.END)
        words = len(content.split())
        characters = len(content) - 1
        status.config(text=f"Words: {words} | Characters: {characters}")

    text_widget.bind("<KeyRelease>", update_status)

    return status
