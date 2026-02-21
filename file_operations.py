from tkinter import filedialog, messagebox
import tkinter as tk

def new_file(text_widget):
    text_widget.delete(1.0, tk.END)


def open_file(root, text_widget):
    file_path = filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        with open(file_path, "r") as file:
            text_widget.delete(1.0, tk.END)
            text_widget.insert(tk.END, file.read())

        # 👇 Change window title here
        root.title(f"My Editor - {file_path}")


def save_file(root, text_widget):
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        with open(file_path, "w") as file:
            file.write(text_widget.get(1.0, tk.END))

        root.title(f"My Editor - {file_path}")
        messagebox.showinfo("Success", "File saved successfully!")
