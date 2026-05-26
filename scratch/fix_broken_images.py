import os
from PIL import Image
import shutil

workspace_dir = r"c:\Users\dines\OneDrive\Desktop\client\Sivam itech"
uploads_dir = os.path.join(workspace_dir, "uploads")
assets_images_dir = os.path.join(workspace_dir, "assets", "images")

print("Fixing leadership profile images...")
# Files to rename / copy
rename_map = {
    "Mr-K-Vijaya-Kumar.png.webp": "Mr-K-Vijaya-Kumar.webp",
    "Mr-K-Vijaya-Kumar.png-400.webp": "Mr-K-Vijaya-Kumar-400.webp",
    "Mr-K-Vijaya-Kumar.png-800.webp": "Mr-K-Vijaya-Kumar-800.webp",
    "Mr-K-Ravi-Kumar.png.webp": "Mr-K-Ravi-Kumar.webp",
    "Mr-K-Ravi-Kumar.png-400.webp": "Mr-K-Ravi-Kumar-400.webp",
    "Mr-K-Ravi-Kumar.png-800.webp": "Mr-K-Ravi-Kumar-800.webp"
}

for src_name, dest_name in rename_map.items():
    src_path = os.path.join(uploads_dir, src_name)
    dest_path = os.path.join(uploads_dir, dest_name)
    if os.path.exists(src_path):
        shutil.copy2(src_path, dest_path)
        print(f"Copied {src_name} -> {dest_name}")
    else:
        print(f"Warning: {src_name} not found")

print("\nOptimizing and creating assets/images/careers.webp...")
careers_avif_path = os.path.join(assets_images_dir, "careers.avif")
careers_webp_path = os.path.join(assets_images_dir, "careers.webp")

if os.path.exists(careers_avif_path):
    try:
        img = Image.open(careers_avif_path)
        w, h = img.size
        # Resize to max 1920px as it is a hero image
        max_dim = 1920
        if max(w, h) > max_dim:
            if w > h:
                new_w = max_dim
                new_h = int(h * (max_dim / w))
            else:
                new_h = max_dim
                new_w = int(w * (max_dim / h))
            img_resized = img.resize((new_w, new_h), resample=Image.Resampling.LANCZOS if hasattr(Image, 'Resampling') else Image.LANCZOS)
            img_resized.save(careers_webp_path, 'WEBP', quality=80)
            print(f"Resized & optimized careers.avif -> careers.webp ({new_w}x{new_h})")
        else:
            img.save(careers_webp_path, 'WEBP', quality=80)
            print(f"Optimized careers.avif -> careers.webp")
    except Exception as e:
        print(f"Error processing careers.avif: {e}")
else:
    # Try copying from uploads/careers.webp if it exists
    uploads_careers_path = os.path.join(uploads_dir, "careers.webp")
    if os.path.exists(uploads_careers_path):
        shutil.copy2(uploads_careers_path, careers_webp_path)
        print("Copied uploads/careers.webp -> assets/images/careers.webp")
    else:
        print("Error: Could not find any source for careers image!")

print("\nImage fix complete.")
