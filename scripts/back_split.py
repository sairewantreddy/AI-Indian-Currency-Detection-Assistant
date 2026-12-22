import os
import shutil
import random

def distribute_background_images():
    # 1. Define exact paths based on your VS Code workspace
    bg_source_dir = "datasets/Indian currency dataset v1/training/Background"
    dataset_base = "datasets/My_Dataset"
    # 2. Set your split ratio (80% Train, 20% Valid)
    train_ratio = 0.8
    # Grab all valid image files from the Background folder
    bg_images = [f for f in os.listdir(bg_source_dir) if f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    if not bg_images:
        print("No images found in the Background folder. Check your path!")
        return
    # Shuffle them so you get a random mix in both sets
    random.shuffle(bg_images)
    # Calculate the exact number of images for the split
    split_idx = int(len(bg_images) * train_ratio)
    train_images = bg_images[:split_idx]
    valid_images = bg_images[split_idx:]
    # Helper function to handle the copying and txt file generation
    def process_split(image_list, split_folder_name):
        # Assumes standard YOLO internal structure: train/images and train/labels
        img_dest_dir = os.path.join(dataset_base, split_folder_name, "images")
        lbl_dest_dir = os.path.join(dataset_base, split_folder_name, "labels")
        # Ensure the destination folders actually exist
        os.makedirs(img_dest_dir, exist_ok=True)
        os.makedirs(lbl_dest_dir, exist_ok=True)
        for img_name in image_list:
            # Copy the image file
            src_img_path = os.path.join(bg_source_dir, img_name)
            dest_img_path = os.path.join(img_dest_dir, img_name)
            shutil.copy2(src_img_path, dest_img_path)
            # Generate the empty 0-byte .txt file
            base_name = os.path.splitext(img_name)[0]
            label_path = os.path.join(lbl_dest_dir, f"{base_name}.txt")
            with open(label_path, 'w') as f:
                pass
        return len(image_list)
    print(f"Found {len(bg_images)} total background images. Starting distribution...")
    # Process both splits
    train_count = process_split(train_images, "train")
    valid_count = process_split(valid_images, "valid")
    print(f"✅ Success! Copied {train_count} images to Training and {valid_count} to Validation.")

if __name__ == "__main__":
    distribute_background_images()