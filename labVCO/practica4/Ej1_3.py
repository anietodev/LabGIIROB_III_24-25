import matplotlib.pyplot as plt 
import numpy as np 
from PIL import Image 
import cv2

# Leer la imagen en escala de grises
img = cv2.imread('baraja_poker1/0000.jpg', cv2.IMREAD_GRAYSCALE)

# Aplicar diferentes metodos de umbralizacion
ret, thresh1 = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)
ret, thresh2 = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY_INV)
ret, thresh3 = cv2.threshold(img, 127, 255, cv2.THRESH_TRUNC)
ret, thresh4 = cv2.threshold(img, 127, 255, cv2.THRESH_TOZERO)
ret, thresh5 = cv2.threshold(img, 127, 255, cv2.THRESH_TOZERO_INV)

# Titulos para cada imagen umbralizada
titles = ['Imagen Original', 'BINARY', 'BINARY_INV', 'TRUNC', 'TOZERO', 'TOZERO_INV']

# Imagenes correspondientes a los titulos
images = [img, thresh1, thresh2, thresh3, thresh4, thresh5]

# Mostrar todas las imagenes
for i in range(6):
    plt.subplot(2, 3, i+1), plt.imshow(images[i], 'gray', vmin=0, vmax=255)
    plt.title(titles[i])
    plt.xticks([]), plt.yticks([])

plt.show()