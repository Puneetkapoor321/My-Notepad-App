
# Theme and Font Configuration for the Note-Taking App

THEMES = {
    "Midnight Blue": {
        "sidebar_bg": "#1e293b",
        "editor_bg": "#0f172a",
        "text_color": "#f8fafc",
        "accent_color": "#38bdf8",
        "toolbar_bg": "#1e293b",
        "button_bg": "#334155",
        "heading_font": ("Inter", "Segoe UI", "Arial"),
        "body_font": ("Inter", "Segoe UI", "Arial")
    },
    "Notion Pro": {
        "sidebar_bg": "#f7f6f3",
        "editor_bg": "#ffffff",
        "text_color": "#37352f",
        "accent_color": "#2383e2",
        "toolbar_bg": "#f7f6f3",
        "button_bg": "#e1e1e1",
        "heading_font": ("SF Pro Display", "Segoe UI", "Arial"),
        "body_font": ("SF Pro Display", "Segoe UI", "Arial")
    },
    "Soft Pastel": {
        "sidebar_bg": "#fdf2f8",
        "editor_bg": "#fff7ed",
        "text_color": "#431407",
        "accent_color": "#db2777",
        "toolbar_bg": "#fdf2f8",
        "button_bg": "#fbcfe8",
        "heading_font": ("Poppins", "Nunito", "Segoe UI", "Arial"),
        "body_font": ("Nunito", "Segoe UI", "Arial")
    },
    "Modern Light": {
        "sidebar_bg": "#f8fafc",
        "editor_bg": "#ffffff",
        "text_color": "#0f172a",
        "accent_color": "#2563eb",
        "toolbar_bg": "#f8fafc",
        "button_bg": "#e2e8f0",
        "heading_font": ("Segoe UI", "Roboto", "Arial"),
        "body_font": ("Segoe UI", "Roboto", "Arial")
    },
    "Aurora Ink": {
        "sidebar_bg": "#1b1b3a",
        "editor_bg": "#0f0c29",
        "text_color": "#e0e0ff",
        "accent_color": "#8f94fb",
        "toolbar_bg": "#14142b",
        "button_bg": "#2a2a5a",
        "heading_font": ("Playfair Display", "Cormorant Garamond", "Times New Roman"),
        "body_font": ("JetBrains Mono", "Consolas", "Courier New")
    },
    "Matcha Paper": {
        "sidebar_bg": "#e9edc9",
        "editor_bg": "#f6f7eb",
        "text_color": "#3a3a3a",
        "accent_color": "#344e41",
        "toolbar_bg": "#dad7cd",
        "button_bg": "#a3b18a",
        "heading_font": ("Libre Baskerville", "Merriweather", "Lora", "Georgia"),
        "body_font": ("Nunito", "Libre Baskerville", "Segoe UI", "Arial")
    }
}


def get_theme_names():
    return list(THEMES.keys())


def get_theme_config(name):
    return THEMES.get(name, THEMES["Modern Light"])
