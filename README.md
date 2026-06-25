# ScamGuardAI

ScamGuardAI is a lightweight AI-powered Discord moderation bot that detects potentially malicious or scam-like messages using a simple neural network combined with handcrafted text features.

The goal of this project is to build a fast, low-latency scam detection system that can run in real time without heavy transformer models.

---

## How it works

The model uses manually engineered features extracted from messages:

- Presence of links (http, .com)
- Scam-related keywords (free, nitro, gift, win, click)
- Excessive uppercase text
- Presence of safe-context keywords (study, homework, family, coding, etc.)

These features are passed into a small neural network:
- 1 hidden layer (sigmoid activation)
- Output layer producing scam probability

---

## Decision Logic

- If prediction > 0.8 → message is deleted and flagged as scam
- Otherwise → message is ignored

---

## Tech Stack

- Python
- NumPy
- Discord.py
- Simple neural network (manual weights, no deep learning framework)

---

## Model Type

This is a lightweight feed-forward neural network trained on binary classification features.

It is not a transformer model and is designed for speed and simplicity rather than high accuracy.

---

## Features

- Real-time Discord message monitoring
- Lightweight inference (no GPU required)
- Custom feature engineering pipeline
- Fast binary classification (scam / safe)

---

## Limitations

- Rule-based feature extraction limits generalization
- No contextual understanding of messages
- Sensitive to keyword manipulation
- Not robust against adversarial text

---


## Purpose

This project is an early-stage experiment in combining simple machine learning with real-time moderation systems.
