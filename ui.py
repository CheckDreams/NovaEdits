import sys
import os
import subprocess
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout,
    QPushButton, QLabel, QComboBox
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RAW_DIR = os.path.join(BASE_DIR, "clips", "raw")
PROCESSED_DIR = os.path.join(BASE_DIR, "clips", "processed")

os.makedirs(PROCESSED_DIR, exist_ok=True)


def get_video_duration(file_path):
    command = [
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        file_path
    ]
    result = subprocess.run(command, stdout=subprocess.PIPE)
    return float(result.stdout.decode().strip())


def cut_last_15_seconds(input_file):
    duration = get_video_duration(input_file)
    start_time = max(duration - 15, 0)

    output_name = f"nova_{os.path.basename(input_file)}"
    output_file = os.path.join(PROCESSED_DIR, output_name)

    command = [
        "ffmpeg",
        "-y",
        "-ss", str(start_time),
        "-i", input_file,
        "-t", "15",
        "-c:v", "libx264",
        "-preset", "fast",
        "-crf", "18",
        "-c:a", "aac",
        "-b:a", "192k",
        output_file
    ]

    subprocess.run(command)
    return output_file


class NovaEditsUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("NovaEdits V1 - Gamer Engine")
        self.setFixedSize(420, 250)

        layout = QVBoxLayout()

        self.title = QLabel("NovaEdits V1")
        layout.addWidget(self.title)

        # Dropdown
        self.clip_selector = QComboBox()
        self.load_clips()
        layout.addWidget(self.clip_selector)

        # Manual button
        self.manual_button = QPushButton("Crear Clip (Manual)")
        self.manual_button.clicked.connect(self.create_manual)
        layout.addWidget(self.manual_button)

        # Auto button
        self.auto_button = QPushButton("Crear Clip (Último)")
        self.auto_button.clicked.connect(self.create_auto)
        layout.addWidget(self.auto_button)

        self.status = QLabel("")
        layout.addWidget(self.status)

        self.setLayout(layout)

    def load_clips(self):
        if not os.path.exists(RAW_DIR):
            return
        clips = [f for f in os.listdir(RAW_DIR) if f.endswith(".mp4")]
        self.clip_selector.clear()
        self.clip_selector.addItems(clips)

    def get_last_clip(self):
        clips = [f for f in os.listdir(RAW_DIR) if f.endswith(".mp4")]
        if not clips:
            return None
        clips.sort(key=lambda x: os.path.getmtime(os.path.join(RAW_DIR, x)))
        return clips[-1]

    def create_manual(self):
        selected = self.clip_selector.currentText()
        if not selected:
            self.status.setText("No hay clip seleccionado.")
            return

        input_file = os.path.join(RAW_DIR, selected)

        self.status.setText("Exportando (Manual)...")
        QApplication.processEvents()

        output_file = cut_last_15_seconds(input_file)
        self.status.setText(f"Exportado: {os.path.basename(output_file)}")

    def create_auto(self):
        last_clip = self.get_last_clip()
        if not last_clip:
            self.status.setText("No hay clips disponibles.")
            return

        input_file = os.path.join(RAW_DIR, last_clip)

        self.status.setText("Exportando (Auto)...")
        QApplication.processEvents()

        output_file = cut_last_15_seconds(input_file)
        self.status.setText(f"Exportado: {os.path.basename(output_file)}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = NovaEditsUI()
    window.show()
    sys.exit(app.exec_())
