# 📔 My NotePad App: Modern Structured Note-Taking App

[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![UI Framework](https://img.shields.io/badge/UI-CustomTkinter-orange.svg)](https://github.com/TomSchimansky/CustomTkinter)
[![Status](https://img.shields.io/badge/status-active-brightgreen.svg)]()

**My NotePad App** is a professional-grade, modular desktop application built with Python and CustomTkinter. It bridges the gap between simple text editors and complex note-taking suites by providing a structured, aesthetic, and distraction-free environment for organized thought.

---

## 🏗️ Project Vision

The vision behind MyNotePad was to create a desktop productivity tool that prioritizes **visual hierarchy** and **user experience (UX)**. By implementing a "Structured Note" system (Title > Heading > Body) rather than just a flat text area, MyNote App encourages better note organization and improved readability for researchers, students, and developers.

## 🌟 Key Features

### 🖌️ Aesthetic Excellence

- **Dynamic Theme Engine**: Switch between curated presets like _Aurora Ink_ (Dark), _Matcha Paper_ (Light), _Midnight Blue_, and _Notion Pro_.
- **Typography Pairings**: Each theme comes with specific Serif/Sans/Mono font combinations (e.g., Playfair Display paired with JetBrains Mono).
- **Proportional Scaling**: Real-time font size control (A+/A-) that intelligently scales Titles and Headings alongside the body text.

### 📝 Structured Editing

- **Three-Tier Input**: Dedicated fields for Title, Heading, and Body to maintain document structure.
- **Smart Placeholders**: Disappearing prompts that guide the user without cluttering the final data.
- **State-Aware UI**: The interface adapts its colors and fonts on a per-note basis.

### 💾 Robust Persistence & Export

- **JSON-Based Storage**: An internal automatic saving system that preserves content, themes, and zoom levels across sessions.
- **Dual Save System**:
  - **Internal**: `notes_storage.json` for rapid state recovery.
  - **Physical Export**: Export high-quality `.txt`, `.md`, or `.json` files directly to your machine.
- **Note Management**: Side-panel navigation for quick switching, creating, and deleting notes.

---

## 🛠️ Technologies Used

- **Core**: Python 3.x
- **UI Framework**: [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) (Modernized wrapper for Tkinter)
- **Data Handling**: JSON for persistence, OS/Shutil for file exports.
- **Architecture**: Object-Oriented Programming (OOP) with a focus on modularity.

---

## 📂 Project Structure

```text
Notepad Project/
├── main.py             # App orchestration and event handling
├── editor.py           # Structured editor panel logic
├── sidebar.py          # Note list navigation and UI
├── toolbar.py          # Action buttons and theme selector
├── storage.py          # JSON persistence and File Export logic
├── themes.py           # Color palettes and font configuration
├── utils.py            # Helper functions and shortcuts
└── notes_storage.json  # Internal app data (auto-generated)
```

---

## 🧩 Key Technical Decisions

### 1. Modular Architecture

The app follows a strict **Component-Based Architecture**. Each UI element (Toolbar, Sidebar, Editor) is a standalone class inheriting from `ctk.CTkFrame`. This allows for easier debugging, testing, and future scaling without creating "Spaghetti Code."

### 2. State Persistence Logic

Instead of saving only the raw text, the storage system captures the **visual state**. When a note is loaded, the app reconstructs the environment (Theme, Font Size, Fonts) exactly as the user left it, providing a seamless "Flow State" experience.

### 3. Custom Placeholder System

Standard Tkinter doesn't provide placeholders for text boxes. ProNote implements a custom event-bound system (`<FocusIn>`, `<FocusOut>`) to manage professional placeholder behavior that is excluded from data saving.

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher installed on your machine.

### Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Puneetkapoor321/My-Notepad-App.git
   ```
2. Install dependencies:
   ```bash
   pip install customtkinter
   ```

### Running the App

```bash
python main.py
```

---

## 📈 Learning Outcomes & Problem Solving

This project served as a deep dive into:

- **GUI Development**: Mastering the alignment of modern aesthetics with legacy framework limitations.
- **Data Structures**: Managing complex, nested JSON objects for persistent application state.
- **UX Design**: Solving the problem of "Infinite Canvas Fatigue" by providing a structured, guided input system.
- **File Systems**: Implementing a clean export system that converts internal state into user-consumable assets (Markdown/Plaintext).

---

## 🤝 Contributing

Contributions are welcome! If you'd like to improve the theme engine or add new export formats:

1. Fork the Project.
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`).
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`).
4. Push to the Branch (`git push origin feature/AmazingFeature`).
5. Open a Pull Request.

---

## 📜 License

Standalone project created for educational and professional demonstration purposes. MIT License placeholder.

---

_Designed with ❤️ for modern desktop productivity._
