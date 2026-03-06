from PIL import Image
import os

input_dir = "C:/Users/QW192/.openclaw/media/inbound"

# Convert both webp images to png
webp_files = [
    "795ed851-2d17-4dc9-b915-844eef3d90e7.webp",
    "ec240a54-a0d3-467a-9086-bc0b7dc2c794.webp"
]

for webp_file in webp_files:
    webp_path = os.path.join(input_dir, webp_file)
    if os.path.exists(webp_path):
        png_file = webp_file.replace('.webp', '.png')
        png_path = os.path.join(input_dir, png_file)
        
        # Open webp and save as png
        img = Image.open(webp_path)
        img.save(png_path, 'PNG')
        print(f"Converted: {webp_file} -> {png_file}")
    else:
        print(f"Not found: {webp_file}")

# List all files in directory
print("\nFiles in directory:")
for f in os.listdir(input_dir):
    print(f"  {f}")
