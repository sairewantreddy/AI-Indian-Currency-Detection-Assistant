import os
import shutil
import random

def fix_background_split():
    # Your active dataset folders
    train_img_dir = "datasets/My_Dataset/train/images"
    train_lbl_dir = "datasets/My_Dataset/train/labels"
    
    val_img_dir = "datasets/My_Dataset/valid/images"
    val_lbl_dir = "datasets/My_Dataset/valid/labels"
    
    # Ensure validation folders exist
    os.makedirs(val_img_dir, exist_ok=True)
    os.makedirs(val_lbl_dir, exist_ok=True)
    
    # 1. Find ONLY the background images currently sitting in the train folder
    # It looks for files starting with "Background" based on your screenshot
    all_train_imgs = os.listdir(train_img_dir)
    bg_imgs_in_train = [f for f in all_train_imgs if f.lower().startswith("background") and f.lower().endswith(('.jpg', '.jpeg', '.png'))]
    
    if not bg_imgs_in_train:
        print("Could not find any files starting with 'Background' in your train folder!")
        return

    # 2. Pick 40 random background images to move
    random.shuffle(bg_imgs_in_train)
    num_to_move = min(40, len(bg_imgs_in_train)) # Moves 40, or whatever is left if less than 40
    imgs_to_move = bg_imgs_in_train[:num_to_move]
    
    moved_count = 0
    
    # 3. Physically move them and their empty .txt files over to validation
    for img_name in imgs_to_move:
        base_name = os.path.splitext(img_name)[0]
        txt_name = f"{base_name}.txt"
        
        # Move the image
        shutil.move(os.path.join(train_img_dir, img_name), os.path.join(val_img_dir, img_name))
        
        # Move the empty text file
        src_lbl = os.path.join(train_lbl_dir, txt_name)
        if os.path.exists(src_lbl):
            shutil.move(src_lbl, os.path.join(val_lbl_dir, txt_name))
            
        moved_count += 1

    print(f"✅ Boom. Ripped {moved_count} background images out of train and dropped them into validation.")

if __name__ == "__main__":
    fix_background_split()