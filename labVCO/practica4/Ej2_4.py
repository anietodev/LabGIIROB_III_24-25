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

# Aplicar umbralizacion por Otsu
ret_otsu1, otsu1 = cv2.threshold(img1, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
ret_otsu2, otsu2 = cv2.threshold(img2, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
ret_otsu3, otsu3 = cv2.threshold(img3, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

# Aplicar umbralizacion por Triangulo
ret_tri1, tri1 = cv2.threshold(img1, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_TRIANGLE)
ret_tri2, tri2 = cv2.threshold(img2, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_TRIANGLE)
ret_tri3, tri3 = cv2.threshold(img3, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_TRIANGLE)

# Titulos para cada imagen
titles = ['Imagen1', 'Imagen2', 'Imagen3', 
          'Binarizada', 'Binarizada', 'Binarizada',
          'Otsu', 'Otsu', 'Otsu',
          'Triángulo', 'Triángulo', 'Triángulo']

# Crear una lista con imagenes originales y binarizadas 
images = [img1, img2, img3, 
          thresh1, thresh2, thresh3,
          otsu1, otsu2, otsu3,
          tri1, tri2, tri3]

# Mostrar las imagenes 
plt.figure(figsize=(10, 8))
for i in range(12): 
    plt.subplot(4, 3, i+1)
    plt.imshow(images[i], 'gray', vmin=0, vmax=255)
    plt.title(titles[i])
    plt.xticks([]), plt.yticks([])

plt.tight_layout()
plt.show()
