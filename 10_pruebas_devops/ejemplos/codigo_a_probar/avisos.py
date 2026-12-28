from random import random
from threading import Thread
from time import sleep

ENVIADOS = []

def envia(correo):
    sleep(random() / 10)    # el servidor de correo tarda hasta una décima de segundo
    ENVIADOS.append(correo)

def avisa(correo):
    hilo = Thread(target=envia, args=[correo])
    hilo.start()
    return hilo
