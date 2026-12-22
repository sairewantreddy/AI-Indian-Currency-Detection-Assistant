from ultralytics import YOLO


# Load model
model = YOLO("runs/detect/runs/currency_detector_v2/weights/best.pt")


# Detect objects in video
results = model(
    "raw_videos/test.mp4",
    save=True,
    show=True
)


print("Video detection complete")