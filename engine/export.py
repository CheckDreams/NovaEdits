import os
import subprocess

OUTPUT_DIR = os.path.abspath("../clips/processed")

def ensure_output():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

def get_video_duration(input_file):
    cmd = [
        "ffprobe",
        "-v", "error",
        "-show_entries", "format=duration",
        "-of", "default=noprint_wrappers=1:nokey=1",
        input_file
    ]
    result = subprocess.run(cmd, stdout=subprocess.PIPE)
    return float(result.stdout.decode().strip())

def build_filter(ratio):
    if ratio == "16:9":
        return "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2"
    elif ratio == "9:16":
        return "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2"
    elif ratio == "1:1":
        return "scale=1080:1080:force_original_aspect_ratio=decrease,pad=1080:1080:(ow-iw)/2:(oh-ih)/2"
    elif ratio == "4:3":
        return "scale=1440:1080:force_original_aspect_ratio=decrease,pad=1440:1080:(ow-iw)/2:(oh-ih)/2"
    else:
        raise ValueError("Ratio no válido")

def export_last_15(input_file, ratio):
    ensure_output()

    duration = get_video_duration(input_file)
    start_time = max(duration - 15, 0)

    filename = os.path.basename(input_file)
    output_file = os.path.join(OUTPUT_DIR, f"nova_{filename}")

    vf_filter = build_filter(ratio)

    cmd = [
        "ffmpeg",
        "-y",
        "-ss", str(start_time),
        "-i", input_file,
        "-vf", vf_filter,
        "-c:v", "libx264",
        "-preset", "veryfast",
        "-crf", "18",
        "-c:a", "aac",
        output_file
    ]

    subprocess.run(cmd)

    print("Exportado en:", output_file)
