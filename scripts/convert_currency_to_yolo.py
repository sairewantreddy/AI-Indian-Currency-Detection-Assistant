import os
import shutil


RAW = "datasets/Indian_currency_raw"
OUT = "datasets/indian_currency_yolo"


classes = [
    "10",
    "20",
    "50",
    "100",
    "200",
    "500",
    "2000"
]


for split in ["training", "validation"]:

    if split == "training":
        yolo_split = "train"
    else:
        yolo_split = "val"


    img_out = os.path.join(
        OUT,
        "images",
        yolo_split
    )

    label_out = os.path.join(
        OUT,
        "labels",
        yolo_split
    )


    os.makedirs(img_out, exist_ok=True)
    os.makedirs(label_out, exist_ok=True)


    for class_id, cls in enumerate(classes):

        folder = os.path.join(
            RAW,
            split,
            cls
        )


        for img in os.listdir(folder):

            old_path = os.path.join(
                folder,
                img
            )


            new_name = cls + "_" + img


            shutil.copy(
                old_path,
                os.path.join(img_out, new_name)
            )


            txt_name = new_name.replace(
                ".jpg",
                ".txt"
            )


            with open(
                os.path.join(label_out, txt_name),
                "w"
            ) as f:

                f.write(
                    f"{class_id} 0.5 0.5 1.0 1.0"
                )


print("YOLO dataset created")