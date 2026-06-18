import os
from tkinter import Tk, filedialog
from PIL import Image

# ====== SAVE LOCATION ======
save_folder = r"D:\python coding\pixel art\pixel art galary"
# ===========================

pixel_size = 16  # adjust if you want bigger/smaller blocks

# Hide main Tkinter window
root = Tk()
root.withdraw()

# Ask user to select an image
file_path = filedialog.askopenfilename(
    title="Select an image to convert",
    filetypes=[("Image Files", "*.jpg *.jpeg *.png *.bmp")]
)

if not file_path:
    print("❌ No file selected. Exiting.")
    exit()

# Load the image
img = Image.open(file_path).convert("RGB")
w, h = img.size

# Pixel processing
small = img.resize((max(1, w // pixel_size), max(1, h // pixel_size)), Image.NEAREST)
pixel_art = small.resize((w, h), Image.NEAREST)

# Auto number the file: pixel_1, pixel_2, ...
existing = [f for f in os.listdir(save_folder) if f.startswith("pixel_")]
next_number = len(existing) + 1

ext = file_path.split(".")[-1]
save_name = f"pixel_{next_number}.{ext}"
save_path = os.path.join(save_folder, save_name)

# Save the output
pixel_art.save(save_path)

print(f"\n✅ Pixel art saved as: {save_path}")
print("🎉 Done!")
