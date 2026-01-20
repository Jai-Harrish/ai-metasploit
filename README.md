# Metasploit AI Exploit Module Recommender 🔐🤖

This project uses machine learning to recommend Metasploit exploit modules based on Nmap scan results. Built with Python, scikit-learn, and integrated with a CLI and web interface.

## 💡 Features
- Predicts the best Metasploit module based on port, protocol, service, etc.
- CLI tool (`msf-ai scan.xml`)
- Flask web app to upload and view predictions
- Self-trainable model using user-provided scan data

## 📂 Folder Structure
- `msf_ai/` – model, CLI, predictor
- `webapp/` – Flask UI
- `model/` – saved .joblib model + encoders

## 🚀 Quickstart

```bash
pip install -r requirements.txt
python webapp/app.py
```
---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/msf-ai
cd msf-ai
pip install .
```
---
## 🧠 Model Training
```bash
python train_model.py
```

---

## Input Example 
Upload any .xml output from Nmap.
