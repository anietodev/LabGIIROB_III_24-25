import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# Cargar las imágenes 'cameraman.tif' y 'moon.tif'
imagen_cameraman = Image.open('cameraman.tif').convert('L')  # Convertir a escala de grises
imagen_moon = Image.open('moon.tif').convert('L')

# Redimensionar ambas imágenes a 256x256
imagen_cameraman_resized = imagen_cameraman.resize((256, 256), Image.ANTIALIAS)
imagen_moon_resized = imagen_moon.resize((256, 256), Image.ANTIALIAS)

# Convertir las imágenes a arrays de numpy
img_cameraman_array = np.array(imagen_cameraman_resized)
img_moon_array = np.array(imagen_moon_resized)

# Realizar la combinación lineal: S = CAM * 1.8 - MOON * 1.2 + 128
S = (img_cameraman_array * 1.8) - (img_moon_array * 1.2) + 128

# Asegurarse de que los valores estén en el rango [0, 255]
S = np.clip(S, 0, 255)

# Convertir el resultado a entero para poder visualizarlo correctamente
S = S.astype(np.uint8)

# Mostrar las imágenes originales y el resultado de la combinación lineal
plt.figure(figsize=(10, 5))

# Imagen original 'Cameraman'
plt.subplot(1, 3, 1)
plt.imshow(img_cameraman_array, cmap='gray')
plt.title('Cameraman (256x256)')
plt.axis('off')

# Imagen original 'Moon'
plt.subplot(1, 3, 2)
plt.imshow(img_moon_array, cmap='gray')
plt.title('Moon (256x256)')
plt.axis('off')

# Imagen resultado de la combinación lineal
plt.subplot(1, 3, 3)
plt.imshow(S, cmap='gray')
plt.title('Combinación lineal (S)')
plt.axis('off')

plt.tight_layout()
plt.show()
