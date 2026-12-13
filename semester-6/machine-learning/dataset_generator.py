import os
import cv2
import numpy as np
import random

# --- CONFIGURATION ---
SOURCE_DIR = r'D:\Semeser_6\ML\Urdu Alphabet Dataset'  # Folder containing your single images
DEST_DIR = r'D:\Semeser_6\ML\Urdu Alphabet Dataset'                 # Where the augmented folders will be saved
IMAGES_TO_GENERATE = 20                                # Number of images per alphabet

def augment_image(image):
    """Applies random transformations to a single image using OpenCV."""
    h, w = image.shape[:2]
    
    # 1. Random Rotation (between -12 and +12 degrees)
    angle = random.uniform(-12, 12)
    center = (w // 2, h // 2)
    rotation_matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
    # Fill background with white (255, 255, 255) assuming your dataset has a white background
    augmented = cv2.warpAffine(image, rotation_matrix, (w, h), borderValue=(255, 255, 255))
    
    # 2. Random Shift/Translation (up to 8% of width and height)
    max_shift_x = int(w * 0.08)
    max_shift_y = int(h * 0.08)
    shift_x = random.randint(-max_shift_x, max_shift_x)
    shift_y = random.randint(-max_shift_y, max_shift_y)
    
    translation_matrix = np.float32([[1, 0, shift_x], [0, 1, shift_y]])
    augmented = cv2.warpAffine(augmented, translation_matrix, (w, h), borderValue=(255, 255, 255))
    
    # 3. Random Zoom (between 90% and 110%)
    zoom_factor = random.uniform(0.9, 1.1)
    new_w, new_h = int(w * zoom_factor), int(h * zoom_factor)
    resized = cv2.resize(augmented, (new_w, new_h))
    
    # Crop or pad back to original dimensions
    final_image = np.full((h, w, 3), 255, dtype=np.uint8) # Create a blank white canvas
    
    # Calculate cropping/placement coordinates
    start_y = max(0, (h - new_h) // 2)
    start_x = max(0, (w - new_w) // 2)
    end_y = start_y + min(h, new_h)
    end_x = start_x + min(w, new_w)
    
    src_start_y = max(0, (new_h - h) // 2)
    src_start_x = max(0, (new_w - w) // 2)
    src_end_y = src_start_y + (end_y - start_y)
    src_end_x = src_start_x + (end_x - start_x)
    
    final_image[start_y:end_y, start_x:end_x] = resized[src_start_y:src_end_y, src_start_x:src_end_x]
    
    return final_image

# --- MAIN LOOP ---
if not os.path.exists(DEST_DIR):
    os.makedirs(DEST_DIR)

print("Starting augmentation process using OpenCV...")

for filename in os.listdir(SOURCE_DIR):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
        
        # Extract base name and format folder name (e.g., 'Ain_augmented')
        base_name = os.path.splitext(filename)[0]
        folder_name = f"{base_name.capitalize()}"
        save_dir = os.path.join(DEST_DIR, folder_name)
        
        if not os.path.exists(save_dir):
            os.makedirs(save_dir)
            
        # Read the image
        img_path = os.path.join(SOURCE_DIR, filename)
        original_img = cv2.imread(img_path)
        
        if original_img is None:
            print(f"Skipping unreadable image: {filename}")
            continue
            
        # Generate 20 variations
        for i in range(1, IMAGES_TO_GENERATE + 1):
            augmented_img = augment_image(original_img)
            
            # Save with true name formatting (e.g., ain_1.jpg, ain_2.jpg...)
            save_path = os.path.join(save_dir, f"{base_name}_{i}.jpg")
            cv2.imwrite(save_path, augmented_img)
            
        print(f"Generated {IMAGES_TO_GENERATE} images for subfolder: {folder_name}")

print("\nDataset generation complete!")