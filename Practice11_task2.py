from PIL import Image
import os
input_dir = r"C:\Uni\Pictures\my_images"
allowed_extensions = ('.jpg', '.png')
os.makedirs(input_dir, exist_ok=True)
print(f"смотрим папку: {input_dir}")
for filename in os.listdir(input_dir):
    file_path = os.path.join(input_dir, filename)
    ext = os.path.splitext(filename)[1].lower()
    if ext not in allowed_extensions:
        print(f" пропущен: {filename}")
        continue

    print(f"обрабатывается: {filename}")
    try:
        img = Image.open(file_path)
        print(f"размер: {img.size}")
        print(f"формат: {img.format}")
        print(f"цветовая модель: {img.mode}")
        img.show()

    except Exception as e:
        print(f"ошибка при открытии: {e}")
print("готово :)")