# 📂 Photo Organizer — Drag & Drop (Windows)

A simple drag-and-drop photo organizer for Windows.  
Drop any folder containing photos, and the tool automatically organizes them into:

```
Organized/
   YYYY/
      MM/
         DD/
            photo.jpg
```

The app uses EXIF metadata to detect when each photo was taken.  
If EXIF data is missing, it falls back to the file’s last modified timestamp.

## ✨ Features

- 🖱️ Drag and Drop UI — No command line needed  
- 🗂️ Automatic date-based sorting  
- 📸 Uses EXIF DateTimeOriginal when available  
- 📁 Creates a clean Organized/ folder inside the dropped folder  
- ➕ Recursively scans subfolders  
- 📊 Shows a popup summary  
- 📦 Supports JPG, JPEG, PNG, HEIC  

## 🛠️ Installation

Install dependencies:

```
pip install pillow piexif tkinterdnd2
```

## ▶️ How to Run

```
python photo_organizer_gui.py
```

## 📁 Output Structure

```
YourFolder/
   Organized/
      2022/
         01/
            05/
               IMG_0012.jpg
```

## 📦 How It Works

- Extracts EXIF with piexif  
- Falls back to file modified time  
- Uses TkinterDnD for drag-and-drop UI  

## 📄 License

Free for personal use.
