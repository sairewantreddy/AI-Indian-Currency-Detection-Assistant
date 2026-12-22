from ultralytics import YOLO

def main():

    model = YOLO("models/yolo11m.pt")

    model.train(
        data="datasets/My_Dataset/data.yaml",

        epochs=100,
        imgsz=640,

        batch=16,
        workers=4,

        optimizer="AdamW",
        lr0=0.001,

        patience=25,

        degrees=20,
        translate=0.1,
        scale=0.5,
        fliplr=0.0,

        hsv_h=0.015,
        hsv_s=0.7,
        hsv_v=0.4,

        mosaic=0.5,

        device=0,

        project="runs",
        name="currency_detector_yolo11m"
    )


if __name__ == "__main__":
    main()