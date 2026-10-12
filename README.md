## Overview
A computer vision project that uses live camera input and hand-landmark tracking to estimate finger joint angles in real time.

The project explores how visual information can be converted into geometric measurements, providing a foundation for gesture recognition, human–computer interaction, and vision-controlled robotics.

## Features
- Tracks hand landmarks from live camera input.
- Uses landmark coordinates to calculate finger joint angles.
- Processes geometric relationships between points to estimate joint positions and angles.
- Establishes a foundation for gesture recognition and robotic hand control.

## Technologies
- **Language:** Python
- **Libraries:** OpenCV, MediaPipe
- **Concepts:** Computer vision, landmark detection, vector geometry, angle calculation

## How It Works
1. Captures frames from a camera.
2. Detects hand landmarks using a hand-tracking model.
3. Extracts the coordinates of relevant finger joints.
4. Calculates angles using the geometric relationships between landmark points.
5. Uses the resulting measurements as inputs for potential gesture-based applications.

## Potential Applications
- Gesture-controlled interfaces
- Human hand-motion analysis
- Vision-based robotic hand control
- Motion measurement and interactive systems

## Future Improvements
- Add gesture classification for actions such as pointing, pinching, and making a fist.
- Smooth angle measurements to reduce frame-to-frame jitter.
- Add data visualization and angle overlays.
- Integrate with an Arduino-controlled robotic hand.

Developed as a personal project exploring computer vision and the intersection of software, robotics, and human movement.
