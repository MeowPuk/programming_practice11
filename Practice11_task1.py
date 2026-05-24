from PIL import Image, ImageFilter
import os

input_dir = r"C:\Uni\Pictures\my_images"
output_dir = r"C:\Uni\Pictures\filtered_images"
os.makedirs(input_dir, exist_ok=True)
os.makedirs(output_dir, exist_ok=True)
for filename in os.listdir(input_dir):
    if not filename.lower().endswith((".jpg", ".jpeg", ".png")):
        continue

    file_path = os.path.join(input_dir, filename)
    img = Image.open(file_path)
    filtered = img.filter(ImageFilter.CONTOUR)

    name, ext = os.path.splitext(filename)
    output_path = os.path.join(output_dir, f"{name}_filtered{ext}")
    filtered.save(output_path)

    print(f"Обработан: {filename}")

print("готово :3")