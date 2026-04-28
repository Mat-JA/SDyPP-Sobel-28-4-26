# DEO GLORIA

import ExtraerFotogramas
import ProcesarFotogramas
import CrearVideoSobel

def procesar_programa():
    ExtraerFotogramas.extraer_fotogramas("video.mp4", "fotogramas_extraidos")
    ProcesarFotogramas.procesar_imagenes()
    CrearVideoSobel.crear_video()

procesar_programa()