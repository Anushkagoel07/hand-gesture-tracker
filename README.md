# Hand Tracking Model

<p align="center">
  <strong>Real-Time Hand Tracking and Gesture Recognition with Python</strong>
</p>

A computer vision project that uses a webcam to detect hand landmarks, visualize hand movement, and recognize hand gestures in real time. The project provides a foundation for gesture-based human-computer interaction using Python, OpenCV, and MediaPipe.

> **Project status:** This README documents the existing hand-tracking project. GestureFlow integration, virtual mouse control, desktop shortcuts, and any other planned additions are not described as implemented features.

## Table of Contents

- [Overview](#overview)
- [Highlights](#highlights)
- [How It Works](#how-it-works)
- [Technology Stack](#technology-stack)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Installation](#installation)
- [Running the Application](#running-the-application)
- [Gesture Recognition](#gesture-recognition)
- [Configuration and Controls](#configuration-and-controls)
- [Testing](#testing)
- [Troubleshooting](#troubleshooting)
- [Limitations](#limitations)
- [Future Scope](#future-scope)
- [Contributing](#contributing)
- [License](#license)

## Overview

Hand tracking is an important part of computer vision and human-computer interaction. It enables applications to understand hand position and movement without requiring a physical controller.

This project uses a pretrained hand landmark detection model to locate key points on the hand from webcam frames. The detected landmarks can then be visualized and used as input for gesture recognition.

The project focuses on:
- Detecting hands from live camera input
- Tracking hand landmarks across frames
- Visualizing the hand and its landmark connections
- Identifying gestures using landmark positions and geometric relationships
- Keeping the tracking pipeline responsive for real-time use

## Highlights

- Real-time webcam processing for live hand detection and tracking
- 21 hand landmarks per detected hand
- Hand skeleton visualization with landmark connections
- Gesture classification based on hand landmark geometry
- Landmark-based interaction that can serve as input for future applications
- Model self-test for checking the inference pipeline without live camera input
- Regression testing for core behavior where supported by the project tests

## How It Works

The application follows a computer vision pipeline:

```text
Webcam
  |
  v
Capture frame
  |
  v
Pre-process image
  |
  v
Hand landmark detection
  |
  v
Extract 21 hand landmarks
  |
  +--------------------+
  |                    |
  v                    v
Draw hand skeleton   Analyze landmark geometry
  |                    |
  v                    v
Display frame        Classify gesture
                       |
                       v
                 Display result
```

### 1. Webcam Capture
OpenCV reads frames from the selected camera. Each frame is used as input for the hand detection model.

### 2. Image Pre-processing
The captured frame is prepared for inference. Depending on the implementation, this may include resizing and converting the image into the format expected by the model.

### 3. Hand Landmark Detection
MediaPipe's hand landmark model detects the hand and estimates the positions of 21 key landmarks.

These points represent important locations such as:
- Wrist
- Finger joints
- Fingertips
- Thumb joints

### 4. Landmark Visualization
The application draws the detected landmarks and the connections between them to display the hand structure.

### 5. Gesture Classification
The landmark coordinates are analyzed using geometric rules. Relative finger positions, distances, and angles can be used to distinguish gestures.

### 6. Real-Time Display
The processed frame is displayed with the hand tracking visualization and the recognized gesture, where supported by the current implementation.

## Technology Stack

| Technology | Role |
| :--- | :--- |
| **Python** | Main programming language |
| **MediaPipe** | Hand landmark detection |
| **OpenCV** | Webcam access, image processing, and visualization |
| **NumPy** | Numerical and coordinate operations |
| **Geometric calculations** | Rule-based gesture recognition |

## Project Structure

The exact file layout may vary depending on the current repository version. The main application, gesture logic, model asset, dependency file, and tests are the key components.

```text
hand-gesture-tracker/
├── hand_tracking.py       # Main hand tracking application
├── gestures.py            # Gesture classification logic
├── requirements.txt       # Python dependencies
├── models/                # Model assets, if stored locally
├── tests/                 # Regression tests
├── Start.command          # Optional macOS launcher
├── .gitignore
└── README.md
```

### Main Components

| Component | Responsibility |
| :--- | :--- |
| **Hand tracking module** | Captures frames and runs landmark detection |
| **Gesture module** | Interprets landmarks and classifies gestures |
| **Model asset** | Provides the pretrained hand landmark detector |
| **Test suite** | Checks supported core functionality |

## Requirements

Before running the project, make sure you have:
- Python installed (use the version supported by the project's dependencies)
- A working webcam
- Git
- A terminal or command prompt
- Camera permission enabled for your terminal or Python application

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Anushkagoel07/hand-gesture-tracker.git
```

Move into the project directory:

```bash
cd hand-gesture-tracker
```

### 2. Create a virtual environment

A virtual environment keeps the project's Python packages separate from your system Python installation.

**Windows:**
```powershell
py -m venv .venv
```

Activate it:
```powershell
.venv\Scripts\activate
```

**macOS / Linux:**
```bash
python3 -m venv .venv
```

Activate it:
```bash
source .venv/bin/activate
```

When the environment is active, your terminal usually displays `(.venv)` before the prompt.

To leave the virtual environment later, run:
```bash
deactivate
```

### 3. Install dependencies

With the virtual environment activated:

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If the project downloads its pretrained model automatically, an internet connection may be required during the first launch.

## Running the Application

From the project root, activate the virtual environment and run:

```bash
python hand_tracking.py
```

The application should open the webcam and begin processing frames.

If the project supports a camera index argument, you can select another camera using:

```bash
python hand_tracking.py --camera 1
```

Camera index `0` is commonly the default camera. Use the command-line options supported by your current version of the script.

### Exiting

Use the quit key supported by the application. In the current documented workflow, `Q` or `Esc` can be used to close the display window.

## Gesture Recognition

Gesture recognition is performed by analyzing the positions of hand landmarks.

A rule-based classifier can determine whether fingers are extended or folded by comparing landmark coordinates. More complex gestures may use distances or angles between landmarks.

Typical gesture categories for a hand tracking project include:

| Gesture | General landmark pattern |
| :--- | :--- |
| **Open hand** | Most or all fingers extended |
| **Closed fist** | Fingers folded toward the palm |
| **Pointing** | Index finger extended while other fingers are folded |
| **Peace sign** | Index and middle fingers extended |
| **Pinch** | Thumb and another fingertip brought close together |

> The table describes common gesture patterns and does not guarantee that every gesture is implemented in the current version. Refer to the gesture classifier in the source code for the exact supported labels and rules.

## Configuration and Controls

### Camera
If the webcam does not open:
- Check that it is connected and available.
- Close other applications that may be using it.
- Try another camera index if the script supports camera selection.
- Check camera permissions in your operating system.

### Lighting and hand position
For more reliable detection:
- Keep your hand within the camera frame.
- Use a well-lit environment.
- Avoid strong backlighting.
- Keep fingers visible and avoid excessive occlusion.
- Use a simple background when possible.

### Performance
Real-time performance depends on:
- Processor and graphics hardware
- Camera resolution and frame rate
- Model complexity
- Number of hands being tracked
- Image pre-processing and display overhead

Reducing the frame size used for inference can improve speed, although very small images may reduce landmark accuracy.

## Testing

Run the tests included in the repository to check core behavior.

If the project uses Python's `unittest` framework:
```bash
python -m unittest discover -s tests -v
```

If the project uses `pytest`:
```bash
pytest -v
```

Run only the test command supported by the repository's actual test setup.

### Model Self-Test

If the application provides a self-test option, use it to check model initialization and inference without opening a live webcam. For example:

```bash
python hand_tracking.py --self-test
```

Use this command only if `--self-test` is implemented in the current script.

## Troubleshooting

### `ModuleNotFoundError`
Make sure the virtual environment is activated and dependencies are installed:
```bash
pip install -r requirements.txt
```

### Webcam is not detected
- Check that the webcam is connected.
- Verify that the operating system allows camera access.
- Close other applications using the camera.
- Try a different camera index if supported.

### Hand landmarks are unstable
- Improve lighting.
- Keep the hand fully visible.
- Avoid fast movements while testing.
- Reduce background clutter.
- Adjust the inference resolution if the implementation exposes it.

### Application is slow
- Reduce the webcam or inference resolution.
- Close unnecessary applications.
- Check whether the camera is running at the expected frame rate.
- Avoid processing more hands than required.

### Model asset is missing
Check whether the model is downloaded automatically or needs to be placed in the model directory. Follow the model path and download logic in the source code.

## Limitations

- Landmark detection may become unreliable when fingers are hidden or overlap.
- Gesture classification based on geometric rules can be sensitive to hand orientation.
- Lighting, camera quality, and background conditions affect detection.
- The application depends on a functioning webcam.
- Gesture recognition is limited to the classes implemented in the current classifier.

## Future Scope

Possible extensions to the project include:
- Adding more gesture classes
- Improving gesture classification robustness
- Adding temporal gesture recognition
- Supporting gesture-based desktop interaction
- Integrating a virtual mouse
- Adding touchless presentation controls
- Exploring GestureFlow integration as a separate interaction layer

These are possible future improvements and are not represented as completed functionality in this README.

## Contributing

Contributions and suggestions are welcome.

A simple contribution workflow:
1. Fork the repository.
2. Create a feature branch.
3. Make focused changes.
4. Test your changes.
5. Submit a pull request with a clear description.

## License

Check the repository for its current license before using, modifying, or redistributing the code.

---

*Explore computer vision through real-time hand tracking and gesture recognition.*
