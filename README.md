# 🎙️ Meeting Recorder & Summarizer

[![Python](https://img.shields.io/badge/Python-3.8+-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-Web_Framework-green?logo=flask)](https://flask.palletsprojects.com/)
[![Whisper](https://img.shields.io/badge/OpenAI-Whisper-orange?logo=openai)](https://github.com/openai/whisper)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A full-stack Flask web application that **records**, **transcribes**, and **summarizes** your Google Meet meetings — then delivers a polished PDF summary straight to your inbox.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🔐 **User Authentication** | Register & login with Gmail-based accounts (SQLite) |
| 📅 **Google Meet Creation** | Create Google Meet events via Google Calendar API + OAuth 2.0 |
| 🎤 **Audio Recording** | Capture system audio during meetings using FFmpeg (Stereo Mix) |
| 📝 **AI Transcription** | Convert recorded audio to text with OpenAI Whisper |
| 📌 **Smart Summarization** | Generate bullet-point summaries using Facebook BART model |
| 📄 **PDF Generation** | Auto-generate downloadable PDF reports with transcript + summary |
| 📧 **Email Delivery** | Send the PDF summary to the user's email via SMTP |

---

## 🛠️ Tech Stack

- **Backend:** Python 3.8+, Flask
- **AI/ML:** OpenAI Whisper (`base` model), HuggingFace Transformers (`facebook/bart-large-cnn`)
- **Audio Processing:** FFmpeg (DirectShow on Windows)
- **Google APIs:** Google Calendar API, Google OAuth 2.0
- **Database:** SQLite
- **PDF:** FPDF
- **Email:** smtplib (Gmail SMTP)
- **Frontend:** HTML5, CSS3 (Glassmorphism design), Jinja2

---

## 📁 Project Structure

```
final project/
├── app.py                    # Main Flask application (routes, logic)
├── actionbulletpoints.py     # BART-based text summarization module
├── credentials.json          # Google OAuth 2.0 client credentials
├── users.db                  # SQLite database (auto-created)
├── static/
│   ├── styles.css            # Global CSS (glassmorphism theme)
│   └── summary_*.pdf         # Generated meeting summary PDFs
├── templates/
│   ├── home.html             # Landing page
│   ├── login.html            # Login page
│   ├── register.html         # Registration page
│   └── dashboard.html        # Main dashboard (recording, transcription, etc.)
└── .agent/workflows/         # Development workflows
    ├── setup.md              # Environment setup instructions
    ├── run.md                # How to run the app
    └── configure_google_oauth.md  # Google OAuth configuration guide
```

---

## 📋 Prerequisites

Before getting started, ensure you have the following:

1. **Python 3.8+** — [Download Python](https://www.python.org/downloads/)
2. **FFmpeg** — [Download FFmpeg](https://ffmpeg.org/download.html) (must be in your system `PATH`)
3. **Stereo Mix enabled** — Required for system audio capture on Windows
   - Go to **Sound Settings → Recording Devices → Enable Stereo Mix**
4. **Google Cloud Project** — With Calendar API enabled and OAuth 2.0 credentials
   - See [`.agent/workflows/configure_google_oauth.md`](.agent/workflows/configure_google_oauth.md) for a step-by-step guide
5. **Gmail App Password** — For SMTP email delivery
   - Enable 2-Step Verification → Generate an [App Password](https://myaccount.google.com/apppasswords)

---

## 🚀 Installation

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd "final project"

# 2. Create a virtual environment
python -m venv venv

# 3. Activate the virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install flask google-auth google-auth-oauthlib google-api-python-client openai-whisper fpdf transformers torch

# 5. Place your Google OAuth credentials
# Copy your downloaded credentials.json into the project root
```

---

## ▶️ Running the Application

```bash
python app.py
```

The app will start on **http://127.0.0.1:5000**. Open this URL in your browser.

> **Note:** On first run, the Whisper model (`base`) will be downloaded automatically (~140 MB).

---

## 📖 Usage Guide

### 1. Register & Login
- Navigate to the **home page** and click **Register**
- Enter a **Gmail address** and password to create an account
- Log in with your credentials

### 2. Connect Google Account
- On the dashboard, click **Create Google Meet**
- You'll be redirected to Google OAuth consent screen
- Grant Calendar access to allow meeting creation

### 3. Create a Google Meet
- Fill in the **Meeting Title**, **Start Date/Time**, and **End Date/Time**
- Click **Create Google Meet** — a meeting link will be generated

### 4. Record the Meeting
- Paste the Google Meet link (auto-filled if created above)
- Click **Join Meeting & Start Recording** — opens the meeting in a new tab and starts audio capture
- When finished, click **⏹ Stop Recording**

### 5. View Results
- After stopping, the app will:
  - Transcribe the audio using Whisper
  - Generate bullet-point summaries using BART
  - Create a downloadable PDF

### 6. Download or Email the Summary
- Click **📄 Download PDF Summary** to save locally
- Click **📧 Send Summary via Email** to email it to your registered Gmail

---

## ⚙️ Configuration

### Google OAuth (`credentials.json`)
Place your Google Cloud OAuth 2.0 client credentials file in the project root. See the [configure_google_oauth workflow](.agent/workflows/configure_google_oauth.md) for detailed instructions.

### Email SMTP Settings
Update the following in `app.py` (lines 86–87):
```python
SMTP_USERNAME = "your-email@gmail.com"
SMTP_PASSWORD = "your-app-password"
```

### Flask Secret Key
Update the secret key in `app.py` (line 20) for production:
```python
app.secret_key = "your-secure-random-key"
```

---

## ⚠️ Important Notes

- **Windows only** — Audio recording uses DirectShow + Stereo Mix, which is Windows-specific
- **Local development only** — `OAUTHLIB_INSECURE_TRANSPORT` is set for HTTP; use HTTPS in production
- **Passwords stored in plaintext** — This is for demo purposes only; use hashing (e.g., bcrypt) in production
- **Whisper model** — The `base` model is used for speed; upgrade to `medium` or `large` for better accuracy

---

## 📄 License

This project is licensed under the MIT License.
