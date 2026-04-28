# DEO GLORIA

import os
import cv2

def crear_video():

    # Ruta de la carpeta con imágenes
    folder = './fotogramas_sobel'
    video_name = 'video_sobel.mp4'
    fps = 30 # Fotogramas por segundo

    images = [img for img in os.listdir(folder) if img.endswith(".png")]
    images.sort() # Ordenar imágenes si es necesario

    # Leer la primera imagen para obtener dimensiones
    frame = cv2.imread(os.path.join(folder, images[0]))
    height, width, layers = frame.shape

    # Definir el codec y crear el objeto VideoWriter
    fourcc = cv2.VideoWriter_fourcc(*'mp4v') # o 'MJPG'
    video = cv2.VideoWriter(video_name, fourcc, fps, (width, height))

    for image in images:
        img_path = os.path.join(folder, image)
        frame = cv2.imread(img_path)
        video.write(frame) # Añadir frame al video

    cv2.destroyAllWindows()
    video.release() # Liberar el video