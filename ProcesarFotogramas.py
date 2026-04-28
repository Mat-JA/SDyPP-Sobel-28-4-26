# DEO GLORIA

import os
import cv2
import numpy as np

def extraer_posicion(ruta_imagen):
    texto = ruta_imagen
    posicion = texto[29:33]

    return posicion

def crear_sobel(ruta_imagen, ruta_sobel):
    
    posicion = int(extraer_posicion(ruta_imagen))

    # 1. Cargar la imagen
    img = cv2.imread(ruta_imagen)

    # 2. Convertir a escala de grises
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 3. Aplicar filtro Sobel (gradiente en X e Y)
    # cv2.CV_64F para manejar valores negativos de borde
    sobelx = cv2.Sobel(gray, cv2.CV_64F, 1, 0, ksize=3)
    sobely = cv2.Sobel(gray, cv2.CV_64F, 0, 1, ksize=3)

    # Convertir de vuelta a 8-bit para visualizar
    sobelx = np.uint8(np.absolute(sobelx))
    sobely = np.uint8(np.absolute(sobely))

    # Combinar bordes (Magnitud del gradiente)
    sobel_total = cv2.bitwise_or(sobelx, sobely)

    cv2.imwrite(os.path.join(ruta_sobel, f"sobel_{posicion:04d}.png"), sobel_total)
    cv2.destroyAllWindows()


def procesar_imagenes():
    ruta_carpeta_origen = './fotogramas_extraidos'

    ruta_carpeta_sobel = "fotogramas_sobel"
    if not os.path.exists(ruta_carpeta_sobel):
        os.makedirs(ruta_carpeta_sobel)

    for f in os.listdir(ruta_carpeta_origen):

        if os.path.isfile(os.path.join(ruta_carpeta_origen, f)):

            crear_sobel(os.path.join(ruta_carpeta_origen, f), ruta_carpeta_sobel)