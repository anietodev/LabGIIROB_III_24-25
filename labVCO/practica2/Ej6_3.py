import cv2
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# Cargar la imagen con matplotlib para ginput
img_name = 'Santa-Maria-Micaela-2.jpg'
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

# Cargar la imagen
img_cv = cv2.imread(img_name)

# Obtener la matriz de transformación perspectiva
M = cv2.getPerspectiveTransform(outs, pts_dst)

# Aplicar la transformación perspectiva
warped_img = cv2.warpPerspective(img_cv, M, (square_size, square_size))

# Mostrar la imagen original y la transformada
plt.subplot(121)
plt.imshow(cv2.cvtColor(img_cv, cv2.COLOR_BGR2RGB))
plt.title("Imagen Original")

# Mostrar la imagen transformada
plt.subplot(122)
plt.imshow(cv2.cvtColor(warped_img, cv2.COLOR_BGR2RGB)) 
plt.title("Imagen Transformada")

plt.show()
