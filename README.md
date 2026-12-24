# Motion Detection Alarm

A Python real-time motion detection system that detects changes between consecutive camera frames and provides an audio alert when motion is detected.

## Overview

This project uses a webcam to continuously compare consecutive video frames. The image is divided into small blocks, and significant differences between corresponding blocks are detected as motion.

When motion is detected, the system:
- Displays the detected area on the camera feed.
- Records the detected position.
- Plays an audio alert.
- Keeps track of detected motion for a limited period of time.

## Requirements

- Python
- OpenCV
- NumPy
- Pygame

## Installation

Install the required libraries:

```bash
pip install opencv-python numpy pygame
```

## Usage

Set the path to your audio file in the Python script:

```python
sound_file_path = r"path/to/your/audio.wav"
```

Then run the program:

```bash
python motion-detection-alarm.py
```

The webcam will open and the system will start monitoring for motion.

Press `q` to exit the program.

## Features

- Real-time motion detection
- Webcam-based monitoring
- Block-based frame comparison
- Motion position tracking
- Audio alert
- Visual indication of detected motion

## Future Improvements

- Adjustable motion detection threshold
- Configurable block size
- Multiple alert sounds
- Motion detection sensitivity settings
- Recording detected events
- Improved motion detection performance
