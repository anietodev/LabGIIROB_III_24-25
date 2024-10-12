import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# Cargar las imágenes 'cameraman.tif' y 'moon.tif'
imagen_cameraman = Image.open('cameraman.tif').convert('L')  # Convertir a escala de grises
imagen_moon = Image.open('moon.tif').convert('L')

# Redimensionar ambas imágenes a 256x256
imagen_cameraman_resized = imagen_cameraman.resize((256, 256))
imagen_moon_resized = imagen_moon.resize((256, 256))

# Convertir las imágenes a arrays de numpy
img_cameraman_array = np.array(imagen_cameraman_resized)
img_moon_array = np.array(imagen_moon_resized)

# Realizar la combinación lineal
S = (img_cameraman_array * 1.8) - (img_moon_array * 1.2) + 128

# Asegurarse de que los valores estén en el rango [0, 255]
S = np.clip(S, 0, 255)

# Mostrar imagen
plt.imshow(S, cmap='gray')
plt.show()
