import os
import shutil
import random

base = "datasets/My_Dataset/Indian_Currency_dataset"

images = base + "/images"
labels = base + "/labels"

output = "datasets/My_Dataset"

train_ratio = 0.8

files = os.listdir(images)
random.shuffle(files)

split = int(len(files) * train_ratio)

train = files[:split]
valid = files[split:]


def move(files, folder):

    os.makedirs(f"{output}/{folder}/images", exist_ok=True)
    os.makedirs(f"{output}/{folder}/labels", exist_ok=True)

    for img in files:

        shutil.copy(
            f"{images}/{img}",
            f"{output}/{folder}/images/{img}"
        )

        label = img.rsplit(".",1)[0] + ".txt"

        shutil.copy(
            f"{labels}/{label}",
            f"{output}/{folder}/labels/{label}"
        )


move(train, "train")
move(valid, "valid")

print("Done")
print("Train:", len(train))
print("Valid:", len(valid))