import os
import json
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJECTS_DIR = os.path.join(BASE_DIR, "projects")


def create_project(project_name, clip_list, ratio="16:9", duration=15):
    os.makedirs(PROJECTS_DIR, exist_ok=True)

    safe_name = project_name.replace(" ", "_").lower()
    project_path = os.path.join(PROJECTS_DIR, safe_name)

    if os.path.exists(project_path):
        raise Exception("El proyecto ya existe.")

    os.makedirs(project_path)

    config = {
        "project_name": project_name,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "clips": clip_list,
        "ratio": ratio,
        "duration_seconds": duration,
        "exports": []
    }

    config_path = os.path.join(project_path, "config.json")

    with open(config_path, "w") as f:
        json.dump(config, f, indent=4)

    return project_path


def load_project(project_name):
    safe_name = project_name.replace(" ", "_").lower()
    project_path = os.path.join(PROJECTS_DIR, safe_name)
    config_path = os.path.join(project_path, "config.json")

    if not os.path.exists(config_path):
        raise Exception("Proyecto no encontrado.")

    with open(config_path, "r") as f:
        return json.load(f)
