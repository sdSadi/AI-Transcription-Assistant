from pathlib import Path
from PySide6.QtCore import Qt
from PySide6.QtGui import QImage

folder = Path(r"")
files = {
    "microphone.png": "record_small.png",
    "cloud_upload.png": "upload_small.png",
}
SIZE = 48

for source, target in files.items():
    image = QImage(str(folder / source))
    if image.isNull():
        print("Could not open", folder / source)
        continue
    if image.width() > SIZE or image.height() > SIZE:  # only shrink, never enlarge
        image = image.scaled(SIZE, SIZE, Qt.KeepAspectRatio, Qt.SmoothTransformation)
    if image.save(str(folder / target)):
        print(f"Saved {target}: {image.width()} x {image.height()}")
    else:
        print("Could not save", target)
