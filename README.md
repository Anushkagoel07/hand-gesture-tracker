# Hand Tracking Model

A real-time computer vision project that detects and tracks hand landmarks using **MediaPipe Hand Landmarker**. The application visualizes hand landmarks, draws the hand skeleton, and recognizes basic hand gestures using geometric rules.

## Overview

This project demonstrates real-time hand tracking and gesture recognition through a webcam. It uses MediaPipe's pretrained Hand Landmarker model to identify hand landmarks and applies geometric calculations to classify gestures. The system is designed to provide a lightweight and interactive foundation for exploring computer vision and human-computer interaction.

## Features

- **Real-Time Hand Tracking** — Detects and tracks hand landmarks from webcam input.
- **21 Hand Landmarks** — Identifies key points across the palm and fingers.
- **Hand Skeleton Visualization** — Displays connections between detected landmarks.
- **Gesture Recognition** — Recognizes common hand gestures:
  - Open Palm
  - Closed Fist
  - Peace Sign
  - OK Sign
- **Gesture Stabilization** — Reduces inconsistent gesture labels during movement.
- **Camera Selection** — Supports selecting different camera devices.
- **Self-Test Mode** — Runs a model check without requiring webcam access.
- **Regression Tests** — Includes camera-independent tests for core functionality.

## Tech Stack

| Technology | Purpose |
| :--- | :--- |
| **Python** | Core application |
| **MediaPipe** | Hand landmark detection |
| **OpenCV** | Webcam input and visualization |
| **NumPy** | Numerical operations |
| **Geometric Rules** | Gesture classification |

## Project Structure

```text
hand-tracking-model/
│
├── tests/
│   └──                     # Regression tests
│
├── models/
│   └── hand_landmarker.task
│
├── hand_tracking.py        # Main tracking application
├── gestures.py             # Gesture classification
├── requirements.txt        # Python dependencies
├── Start.command           # macOS launcher
├── .gitignore
└── README.md