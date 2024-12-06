import matplotlib.pyplot as plt 
import numpy as np 
from PIL import Image 
import cv2

# Cargar imagenes 
img1 = cv2.imread('baraja_poker1/0000.jpg', cv2.IMREAD_GRAYSCALE) 
img2 = cv2.imread('baraja_poker1/0002.jpg', cv2.IMREAD_GRAYSCALE) 
img3 = cv2.imread('baraja_poker1/20210315_125126.jpg', cv2.IMREAD_GRAYSCALE) 

# Aplicar umbralizacion binaria 
ret1, thresh1 = cv2.threshold(img1, 127, 255, cv2.THRESH_BINARY)
ret2, thresh2 = cv2.threshold(img2, 127, 255, cv2.THRESH_BINARY)
ret3, thresh3 = cv2.threshold(img3, 127, 255, cv2.THRESH_BINARY)

# Titulos para cada imagen
titles = ['Imagen1', 'Imagen2', 'Imagen3', 
          'Imagen1_Binarizada', 'Imagen2_Binarizada', 'Imagen3_Binarizada']

# Crear una lista con imagenes originales y binarizadas
images = [img1, img2, img3, thresh1, thresh2, thresh3]

# Mostrar las imagenes 
for i in range(6): 
    plt.subplot(2, 3, i+1)
    plt.imshow(images[i], 'gray', vmin=0, vmax=255)
    plt.title(titles[i])
    plt.xticks([]), plt.yticks([])

plt.show()
