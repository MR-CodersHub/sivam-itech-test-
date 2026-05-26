import os
from PIL import Image

uploads_dir = r"c:\Users\dines\OneDrive\Desktop\client\Sivam itech\uploads"
files = os.listdir(uploads_dir)

converted_count = 0
savings = 0

print("Starting image optimization & WebP conversion...")

for file in files:
    if file == 'favicon.png':
        continue
    if file.lower().endswith(('.png', '.jpg', '.jpeg')):
        # Skip original massive files that already have corresponding _opt.webp or are unused
        if file in ['logo.png', 'about-hero-team.jpg', 'bolero-brake-pad.jpg', 'ertiga-brake-pad.jpg', 'shift-brake-pad.jpg', 'telco-brake-pad.jpg']:
            print(f"Skipping original source asset (already has _opt.webp or unused): {file}")
            continue
            
        src_path = os.path.join(uploads_dir, file)
        dest_filename = os.path.splitext(file)[0] + '.webp'
        dest_path = os.path.join(uploads_dir, dest_filename)
        
        try:
            old_size = os.path.getsize(src_path)
            img = Image.open(src_path)
            # Save as WebP with 85% quality (excellent high-quality baseline)
            img.save(dest_path, 'WEBP', quality=85)
            new_size = os.path.getsize(dest_path)
            
            savings_bytes = old_size - new_size
            savings += savings_bytes
            converted_count += 1
            print(f"Converted: {file} -> {dest_filename}")
            print(f"  Old size: {old_size / 1024:.2f} KB | New size: {new_size / 1024:.2f} KB | Saved: {savings_bytes / 1024:.2f} KB")
        except Exception as e:
            print(f"Error converting {file}: {e}")

print(f"\nDone! Converted {converted_count} files.")
print(f"Total space saved: {savings / 1024 / 1024:.2f} MB")
