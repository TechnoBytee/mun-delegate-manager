<div align="center">

<img src="assets/logo.png" alt="MUN Delegate Manager Logo" width="140"/>

# MUN Delegate Manager

**A desktop application for Model United Nations conferences — delegate management, speech timers, penalty cards, and dual-screen projection.**

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PyQt5](https://img.shields.io/badge/GUI-PyQt5-41CD52?style=for-the-badge&logo=qt&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

<img src="assets/screenshots/main_dark.png" alt="Main window" width="720"/>

</div>

---

Running a MUN committee is chaos: paper speaker lists, a phone stopwatch, sticky notes for penalties. **MUN Delegate Manager** replaces all of that with a single app built for the dais — track every delegate, time speeches with audio cues, enforce procedure with yellow/red cards, and project the current speaker to the big screen automatically.

## ✨ Features

- 🗂️ **Delegate Management** — Add delegates with name, country, and photo. Photos are cropped to a circular frame with per-view zoom & position control.
- ⏱️ **Speech Timer** — Quick presets (1 / 2 / 3 / 5 min) or manual duration (10–600 s), with start / pause / reset controls and audio cues.
- 🟨🟥 **Penalty Card System** — Yellow and red cards with confirmation dialogs. Two yellow cards automatically convert to a red card. Banned delegates are locked out of speaking.
- 📽️ **Dual-Screen Projection** — The current speaker appears fullscreen on the projector with photo, name, country, and a live timer that changes color in the final 10 seconds.
- 🖼️ **Screensaver Backgrounds** — Set any image or animated GIF as the projection idle background, with zoom and position editing.
- 📊 **Statistics** — Per-delegate speech count, total speaking time, and average speech length.
- 🔊 **Sound Effects** — Adjustable start, pause, tick-tock, and end sounds with live test buttons.
- 🌗 **Dark & Light Themes** — One-click theme switching.
- 🌐 **Bilingual Interface** — Full Turkish and English support (TR/EN toggle).
- 🪟 **Polished Desktop UX** — Frameless custom title bar, drag & resize, responsive card grid, and JSON auto-save.

## 📸 Screenshots

| Main Window (Light) | Projection Screen |
| --- | --- |
| <img src="assets/screenshots/main_light.png" width="420"/> | <img src="assets/screenshots/projection.png" width="420"/> |

| Speech Timer | Penalty Cards |
| --- | --- |
| <img src="assets/screenshots/speech.png" width="420"/> | <img src="assets/screenshots/penalties.png" width="420"/> |

| Settings | Photo Frame Editor |
| --- | --- |
| <img src="assets/screenshots/settings.png" width="420"/> | <img src="assets/screenshots/photo_editor.png" width="420"/> |

| Delegate Menu | Main Window (Dark) |
| --- | --- |
| <img src="assets/screenshots/menu.png" width="420"/> | <img src="assets/screenshots/main_dark.png" width="420"/> |

## 🚀 Getting Started

### Prerequisites

- [Python](https://www.python.org/downloads/) 3.8 or newer (Windows)
- [PyQt5](https://pypi.org/project/PyQt5/)

### Installation

```bash
# Clone the repository
git clone https://github.com/TechnoBytee/mun-delegate-manager.git
cd mun-delegate-manager

# Install dependencies
pip install PyQt5

# Run the app
python mun_app.py
```

### Build a Standalone EXE (Optional)

Package the app into a single portable `.exe` with [PyInstaller](https://pyinstaller.org/):

```bash
pip install pyinstaller
pyinstaller mun_app.spec
```

The executable will be created in the `dist/` folder.

## 📖 Usage Guide

### 1. Add Delegates

Click **Add Delegate**, enter the name and country, and optionally select a photo. Use the built-in editor to zoom (5%–500%) and reposition the photo inside its circular frame — with a live preview.

### 2. Run a Speech

Click any delegate card and choose **Speak**:

- Pick a quick duration (1, 2, 3, or 5 minutes) or set a manual time (10–600 s)
- **Start / Pause / Reset** the countdown
- A beep plays on start; a tick-tock sounds during the final 10 seconds
- Click **Show Screen** to project the speaker to the big screen — the projection updates live as the timer runs

### 3. Enforce Procedure with Cards

Open a delegate and choose **Penalties**, or give cards directly from the speech window:

| Card | Meaning | Effect |
| --- | --- | --- |
| 🟨 Yellow | Minor violation | Delegate may continue speaking; **2 yellows → automatic red card** |
| 🟥 Red | Serious violation | Delegate is **BANNED** and cannot receive speaking permission until the card is removed |

Every delegate card displays its card badges at a glance, and banned delegates are highlighted in red everywhere in the app.

### 4. Projection Screen

In **Settings → Screen**:

- Choose which monitor the moderator uses and which one the committee sees
- Enable fullscreen projection for a clean, black-background speaker view
- Set an image or GIF as an idle screensaver background, fine-tuned with zoom and X/Y position

### 5. Sounds & Interface

- **Settings → Sound**: adjust start, pause, tick, and end volumes — each with a test button
- **☀ / ☾** button toggles dark and light themes
- **TR / EN** button switches the entire interface language
- All data (delegates, cards, stats, settings) is saved automatically to JSON files next to the app

## 💡 Tips

- Resize the window freely — the delegate grid scales with it (3–5 columns)
- Photos can be framed separately for the card, speech window, projection, and info view
- Cards can be given mid-speech without stopping the timer
- The projection screen opens automatically on the configured display

## 🗂️ Project Structure

```
mun-delegate-manager/
├── mun_app.py            # Complete application (single file)
├── mun_app.spec          # PyInstaller build configuration
├── mun.ico               # Application icon
├── assets/
│   ├── logo.png          # Project logo
│   └── screenshots/      # Screenshots used in this README
├── LICENSE
└── README.md
```

## 🛠️ Built With

- [Python](https://www.python.org/) — core language
- [PyQt5](https://www.riverbankcomputing.com/software/pyqt/) — GUI framework (widgets, animations, multimedia)
- [PyInstaller](https://pyinstaller.org/) — standalone executable packaging

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

## 👤 Developer

**SoftyCode** — built by Ebubekir Akçay

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Ebubekir_Akçay-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/ebubekirakcay/)

<div align="center">
© 2026 SoftyCode — All rights reserved
</div>
