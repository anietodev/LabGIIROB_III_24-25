import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# Cargar la imagen en formato RGB
filename = 'greens.jpg'
imagen_rgb = Image.open(filename)

# Convertir la imagen a un array de numpy
imagen_array = np.array(imagen_rgb)

# Separar los tres canales de color: R, G, B
canal_rojo = imagen_array[:, :, 0]  # Canal R
canal_verde = imagen_array[:, :, 1]  # Canal G
canal_azul = imagen_array[:, :, 2]  # Canal B

# Mostrar las imágenes de los canales
plt.figure(figsize=(12, 6))

# Imagen original
plt.subplot(1, 4, 1)
plt.imshow(imagen_rgb)
plt.title('Imagen original')
plt.axis('off')

# Canal rojo
plt.subplot(1, 4, 2)
plt.imshow(canal_rojo, cmap='gray')
plt.title('Canal Rojo (R)')
plt.axis('off')

# Canal verde
plt.subplot(1, 4, 3)
plt.imshow(canal_verde, cmap='gray')
plt.title('Canal Verde (G)')
plt.axis('off')

# Canal azul
plt.subplot(1, 4, 4)
plt.imshow(canal_azul, cmap='gray')
plt.title('Canal Azul (B)')
plt.axis('off')

# Mostrar las imágenes
plt.tight_layout()
plt.show()
