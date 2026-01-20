# MSF-AI: AI-Powered Exploit Recommendation System

`msf-ai` is a command-line tool that uses machine learning to predict whether an exploit is likely to succeed based on Nmap scan results. It integrates artificial intelligence into the Metasploit workflow to assist penetration testers in prioritizing exploit attempts.

---

## 🔍 Features

- 📦 Accepts standard Nmap XML output files
- 🤖 Predicts exploit success/failure using a trained ML model
- 📊 Outputs classification confidence (probability)
- 💡 Works offline, lightweight, CLI-friendly
- 🧠 Trained on synthetic + real-world scan data (DVWA, Metasploitable, CIC IDS)

---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/msf-ai
cd msf-ai
pip install .

