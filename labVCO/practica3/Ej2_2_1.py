import numpy as np 
import cv2  
from matplotlib import pyplot as plt

# Cargar la imagen
img = cv2.imread('clahe_1.png')
# Convertir la imagen a niveles de gris
img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Mostrar la imagen en niveles de gris
plt.figure(figsize=(10,4))
plt.subplot(1, 2, 1)
plt.imshow(img_gray, cmap='gray')

# Calcular el histograma 
hist_gray = cv2.calcHist([img_gray], [0], None, [256], [0,256])

# Mostrar el histograma 
plt.subplot(1, 2, 2)
plt.plot(hist_gray, color='k')
plt.xlim([0, 256])
plt.show()

# Ecualizar el histograma
clahe = cv2.createCLAHE(clipLimit, tileGridSize) 
img_dst = clahe.apply(img) 

# Mostrar la imagen ecualizada
plt.figure(figsize=(10,4))
plt.subplot(1, 2, 1)
plt.imshow(img_dst, cmap='gray')

# Calcular el histograma ecualizado
hist_eq = cv2.calcHist([clahe], [0], None, [256], [0,256])

# Mostrar el histograma
plt.subplot(1, 2, 2)
plt.plot(hist_eq, color='k')
plt.xlim([0, 256])
plt.show()


