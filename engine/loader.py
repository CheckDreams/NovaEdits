import os
import subprocess

RAW_DIR = "../clips/raw"
OUT_DIR = "../output"
CLIP_LENGTH = 15

# 👇 cambia solo esto
ASPECT_RATIO = "9:16"  # 16:9 | 9:16 | 1:1 | 4:3

RATIOS = {
    "16:9": (1920, 1080),
    "9:16": (1080, 1920),
    "1:1":  (1080, 1080),
    "4:3":  (1440, 1080),
}

os.makedirs(OUT_DIR, exist_ok=True)

def process_clips():
    if ASPECT_RATIO not in RATIOS:
        print("❌ Ratio no soportado")
        return

    W, H = RATIOS[ASPECT_RATIO]

    clips = os.listdir(RAW_DIR)
    if not clips:
        print("⚠️ No hay clips en raw/")
        return

    for clip in clips:
        if not clip.lower().endswith((".mp4", ".mkv", ".mov")):
            continue

        input_path = os.path.join(RAW_DIR, clip)
        output_path = os.path.join(
            OUT_DIR, f"{ASPECT_RATIO.replace(':','x')}_{clip}"
        )

        print(f"🎮 Procesando {clip} → {ASPECT_RATIO}")

        vf = (
            f"scale=w={W}:h={H}:force_original_aspect_ratio=decrease,"
            f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2"
        )

        cmd = [
            "ffmpeg",
            "-y",
            "-sseof", f"-{CLIP_LENGTH}",
            "-i", input_path,
            "-vf", vf,
            "-c:v", "libx264",
            "-preset", "fast",
            "-crf", "18",
            "-c:a", "copy",
            output_path
        ]

        subprocess.run(cmd)

        print(f"✅ Exportado: {output_path}")

if __name__ == "__main__":
    process_clips()



