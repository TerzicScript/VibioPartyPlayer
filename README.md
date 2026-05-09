# 🎵 VibioPartyPlayer v1.0.0

<div align="center">

**A sleek, real-time social jukebox for synchronized music sessions and effortless crowd requests.**

[Download Latest Release](https://github.com/TerzicScript/VibioPartyPlayer/releases) • [Report Bug](https://github.com/TerzicScript/VibioPartyPlayer/issues) • [Request Feature](https://github.com/TerzicScript/VibioPartyPlayer/issues)

</div>

## 🎯 The Story Behind Vibio

This project started in a local cafe right here in Užice. A friend of mine who runs the shop wanted to throw a party where the crowd actually picked the music, rather than just listening to a static playlist. 

We realized that passing a phone around is a mess and shouting requests over the music never works. So, I built **Vibio**. The idea is simple: the cafe places QR codes on every table, people scan them to request their favorite tracks from their own phones, and the host gets a clean, organized dashboard to manage the vibe and decide what plays next. 

It’s about making the music part of the conversation, not just background noise.

---

## 🎯 Overview

**VibioPartyPlayer** is a specialized web application designed for hosts who want a "clean screen" music experience. Built with Flask and Socket.IO, it allows guests to scan a link and submit YouTube song requests instantly from their phones, while the host manages a beautiful, glassmorphism-styled dashboard.

---

## 📸 Screenshots

| Admin Dashboard | User Request Page |
|:---:|:---:|
| ![Admin UI](images/admin_panel.png) | ![User UI](images/user_panel.png) |

---

## ⚙️ How It Works

The system bridges a Python backend with a real-time web interface to keep the vibe moving without interruptions.

1.  **Real-Time Bridge**: Uses ```Flask-SocketIO``` to push user requests to the admin screen instantly without refreshing.
2.  **Smart Scraping**: Utilizes ```yt-dlp``` to fetch clean titles and high-res thumbnails while avoiding YouTube's heavy ad scripts.
3.  **Iframe Integration**: Controls the YouTube player via the official Iframe API for seamless playback and custom volume handling.

**Directory Structure:**
```text
VibioPartyPlayer/
├── app.py
├── templates/
│   ├── index.html
│   └── admin.html
└── static/
    ├── css/
    └── js/
```

---

### Why Use This?

- Because tracking requests on scraps of paper or messy Excel sheets is a headache you don't need.
- It gives the host total control over the order and flow of the night without the clutter of standard YouTube tabs.

---

## ✨ Features

### Core Features

| Feature | Description |
|---------|-------------|
| **Instant Requests** | Users submit names and songs via mobile; they appear on the host's screen in milliseconds. |
| **Clean Screen UI** | A dark, minimalist aesthetic with independent scrolling for request sidebars. |
| **No-Ads Vibe** | Leverages modern browser capabilities and direct embeds for an uninterrupted experience. |
| **Live Session Control** | Full playback controls (Play/Pause, Next, Volume) built directly into the custom dashboard. |
| **Zero-Clutter Metadata** | Automatically fetches song titles and high-quality artwork using ```yt-dlp```. |

---

## 💾 Download & Installation

### Option 1: Run from Source

**Requirements:**
- Python 3.10 or higher
- [FFmpeg](https://ffmpeg.org/download.html) (Added to your system PATH)
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) (Added to your system PATH or folder)

**Installation Steps:**

```bash
# Clone the repository
git clone https://github.com/TerzicScript/VibioPartyPlayer.git
cd VibioPartyPlayer

# Install dependencies
pip install -r requirements.txt

# Run the application
python app.py
```

### Option 2: Global Access (via ngrok)

1. Open a terminal and start the app: ```python app.py```
2. In a second terminal, tunnel the port: ```ngrok http 5000```
3. Share the generated ```ngrok-free.app``` link via QR codes!

---

## 🚀 Quick Start Guide

### Step 1: Secure Your Session
Open ```app.py``` and set your ```ADMIN_PASSWORD``` and ```ADMIN_URL``` to your preferred secret values.

### Step 2: Open the Main Stage
Visit your local admin route (e.g., ```http://127.0.0.1:5000/adminpaneldskodsa```) on your laptop and log in.

### Step 3: Let the Crowd In
Have your guests scan the QR code. As they submit songs, they will pop up in your "Live Requests" sidebar!

---

## 🙏 Credits

- **Flask & Socket.IO** - For the lightning-fast real-time communication.
- **yt-dlp** - For being the most reliable way to handle YouTube metadata.
- **Opera GX** - For the inspiration behind the sleek, dark aesthetic.

---

<div align="center">

[⬆ Back to Top](#-vibiopartyplayer-v100)

</div>
