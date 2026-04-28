# DEO GLORIA

#venv ya está preparado
from moviepy import VideoFileClip
import os
import PIL.Image

def extraer_fotogramas(ruta_video, carpeta_salida):
    # 1. Crear la carpeta de salida si no existe
    if not os.path.exists(carpeta_salida):
        os.makedirs(carpeta_salida)

    # 2. Cargar el video
    clip = VideoFileClip(ruta_video)

    # 3. Iterar y guardar fotogramas
    # iter_frames() extrae cada frame sin necesidad de cargar todo el video en memoria
    for i, frame in enumerate(clip.iter_frames()):
        
        nombre_archivo = os.path.join(carpeta_salida, f"frame_{i:04d}.png")
        
        PIL.Image.fromarray(frame).save(nombre_archivo)
        print(f"Guardado: {nombre_archivo}")