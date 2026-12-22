# AI Indian Currency Detection Assistant

A real-time Indian currency recognition and counting system built using **YOLOv11, ByteTrack, Faster-Whisper, Silero VAD, and FastAPI**.

The application detects Indian currency notes through a webcam, tracks detected notes, calculates their total value, and supports voice commands for hands-free interaction.

<img width="1917" height="873" alt="image" src="https://github.com/user-attachments/assets/c26e0894-8820-47be-bd48-f1aa80de334c" />


## Features

- **Currency Detection:** Recognizes six Indian currency denominations: ₹10, ₹20, ₹50, ₹100, ₹200, and ₹500.
- **Object Tracking:** Uses ByteTrack to maintain object identities across video frames.
- **Automated Counting:** Uses a tracking confirmation mechanism to reduce repeated detections.
- **Voice Interaction:** Supports voice commands through speech recognition.
- **Speech Recognition:** Uses Faster-Whisper for converting spoken commands into text.
- **Voice Activity Detection:** Uses Silero VAD to identify speech.
- **Text-to-Speech:** Uses pyttsx3 to provide spoken responses.
- **Web Interface:** React frontend connected to a FastAPI backend for real-time interaction.

## Technology Stack

| Component | Technology |
|---|---|
| Object Detection | YOLOv11 |
| Object Tracking | ByteTrack |
| Computer Vision | OpenCV |
| Speech Recognition | Faster-Whisper |
| Voice Activity Detection | Silero VAD |
| Text-to-Speech | pyttsx3 |
| Backend | FastAPI |
| Frontend | React, Vite |
| Deep Learning | PyTorch |

## Architecture

```mermaid
flowchart TD
    A[Webcam] --> B[YOLOv11 Detection]
    B --> C[ByteTrack]
    C --> D[Currency Identification]
    D --> E[Counting and Total Calculation]

    F[Microphone] --> G[Silero VAD]
    G --> H[Faster-Whisper]
    H --> I[Voice Command Processing]

    E --> J[FastAPI Backend]
    I --> J
    J --> K[React Frontend]
    J --> L[pyttsx3 Voice Response]
```

## Supported Denominations

| Class ID | Currency |
|---|---|
| 0 | ₹10 |
| 1 | ₹20 |
| 2 | ₹50 |
| 3 | ₹100 |
| 4 | ₹200 |
| 5 | ₹500 |

## Project Structure

```text
YOLOv11_Project/
├── api/                # FastAPI backend
├── controller/         # Assistant controller
├── frontend/           # React + Vite interface
├── scripts/            # Training and utility scripts
├── speech/             # Speech recognition and synthesis
├── vision/             # Currency detection and tracking
├── runs/               # Selected training results
├── main.py             # Standalone assistant entry point
├── pipeline.mmd        # System pipeline
├── requirements.txt    # Python dependencies
└── README.md
```

## Model

The project uses a custom-trained YOLOv11 model for detecting six Indian currency denominations.

Model weights are not included in this repository. Place the trained checkpoint at:

```text
models/best.pt
```

The model directory is excluded from Git because trained weights are large binary files.

## Training Results

The YOLOv11m training run produced the following validation metrics:

| Metric | Result |
|---|---:|
| Precision | 95.75% |
| Recall | 93.64% |
| mAP@50 | 96.77% |
| mAP@50-95 | 87.93% |

These are validation metrics from the training run, not measured real-world counting accuracy.

Selected training plots and evaluation results are available under `runs/detect/runs/currency_detector_yolo11m/`.

## Current Limitations

- Requires a working webcam and microphone.
- Detection and counting performance depend on lighting, note visibility, camera quality, and tracking stability.
- Model weights and datasets must be obtained separately.
- The current implementation is designed for local execution rather than public cloud deployment.

## Future Improvements

- Improve duplicate-count prevention and tracking reliability.
- Improve camera lifecycle and error handling.
- Make model configuration and deployment easier.
- Improve speech interaction and command handling.

## License

Add a license before distributing or reusing this project.
