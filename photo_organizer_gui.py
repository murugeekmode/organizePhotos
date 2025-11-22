import os
import shutil
from datetime import datetime
from PIL import Image
import piexif
import tkinter as tk
from tkinter import messagebox
from tkinterdnd2 import DND_FILES, TkinterDnD

# -----------------------------------------
# Extract photo date
# -----------------------------------------
def get_photo_date(path):
    try:
        img = Image.open(path)
        exif_dict = piexif.load(img.info.get("exif", b""))
        date_str = exif_dict.get("Exif", {}).get(piexif.ExifIFD.DateTimeOriginal)

        if date_str:
            return datetime.strptime(date_str.decode(), "%Y:%m:%d %H:%M:%S")
    except:
        pass

    # fallback
    return datetime.fromtimestamp(os.path.getmtime(path))

# -----------------------------------------
# Organize photos
# -----------------------------------------
def organize(folder):
    if not os.path.isdir(folder):
        messagebox.showerror("Error", "That is not a folder.")
        return

    dest_folder = os.path.join(folder, "Organized")

    count = 0

    for root, _, files in os.walk(folder):
        if "Organized" in root:
            continue  # skip already organized folder

        for file in files:
            if not file.lower().endswith((".jpg", ".jpeg", ".png", ".heic")):
                continue

            src_path = os.path.join(root, file)
            date_taken = get_photo_date(src_path)

            year = str(date_taken.year)
            month = f"{date_taken.month:02d}"
            day = f"{date_taken.day:02d}"

            dest_dir = os.path.join(dest_folder, year, month, day)
            os.makedirs(dest_dir, exist_ok=True)

            dest_path = os.path.join(dest_dir, file)
            shutil.copy2(src_path, dest_path)

            count += 1

    messagebox.showinfo("Done", f"Organized {count} photos into:\n{dest_folder}")

# -----------------------------------------
# GUI setup
# -----------------------------------------
def drop(event):
    folder_path = event.data.strip("{}")  # Windows adds braces
    label_var.set(f"Dropped: {folder_path}")
    organize(folder_path)

app = TkinterDnD.Tk()
app.title("Photo Organizer - Drag & Drop")
app.geometry("500x300")
app.resizable(False, False)

label_var = tk.StringVar(value="Drop a Folder Here")
label = tk.Label(
    app,
    textvariable=label_var,
    width=50,
    height=10,
    relief="ridge",
    borderwidth=3,
    bg="#f0f0f0"
)
label.pack(pady=40)

label.drop_target_register(DND_FILES)
label.dnd_bind("<<Drop>>", drop)

app.mainloop()
