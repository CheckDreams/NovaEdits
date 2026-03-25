import os
from engine.project_manager import create_project, load_project, register_export
from engine.export import export_last_15

print("=== NOVA EDITS - EXPORT + PROJECT SYSTEM ===")

project_name = input("Nombre del proyecto: ")
ratio = input("Ratio (16:9, 9:16, 1:1, 4:3): ")

clip_name = "tuclip.mp4"
input_file = os.path.join("clips", "raw", clip_name)

try:
    # Crear proyecto
    create_project(project_name, [clip_name], ratio)
    print("Proyecto creado.")

    # Exportar clip
    exported_path = export_last_15(input_file, ratio)

    # Registrar y copiar al proyecto
    project_copy = register_export(project_name, exported_path)

    print("Video exportado global:", exported_path)
    print("Video copiado al proyecto:", project_copy)

    data = load_project(project_name)
    print("Proyecto actualizado:")
    print(data)

except Exception as e:
    print("Error:", e)


