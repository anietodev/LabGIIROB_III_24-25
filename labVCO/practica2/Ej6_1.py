import cv2
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# Cargar la imagen con matplotlib para ginput
img_name = 'building4.jpg'
img = Image.open(img_name)

# Mostrar la imagen y permitir seleccionar 4 puntos
plt.imshow(img)
pts = plt.ginput(4, timeout=-1)  
plt.close()

# Convertir los puntos a un array de numpy
outs = np.array(pts, dtype=np.float32)

# Definir los puntos de destino (formarán un cuadrado de lado 200x200)
square_size = 200
pts_dst = np.array([[0, 0], [square_size, 0], [square_size, square_size], [0, square_size]], dtype=np.float32)

# Obtener la matriz de transformación perspectiva
M = cv2.getPerspectiveTransform(outs, pts_dst)