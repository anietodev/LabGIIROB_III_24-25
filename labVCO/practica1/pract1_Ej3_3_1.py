import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# Cargar las imágenes 'cameraman.tif' y 'moon.tif'
imagen_cameraman = Image.open('cameraman.tif').convert('L')  
imagen_moon = Image.open('moon.tif').convert('L')

# Redimensionar ambas imágenes a 256x256
imagen_cameraman_resized = imagen_cameraman.resize((256, 256))
imagen_moon_resized = imagen_moon.resize((256, 256))

# Convertir las imágenes a arrays de numpy
img_cameraman_array = np.array(imagen_cameraman_resized)
img_moon_array = np.array(imagen_moon_resized)

# Suma de imágenes
imagen_suma = img_cameraman_array + img_moon_array
imagen_suma = np.clip(imagen_suma, 0, 255)  

# Mostrar imagen
plt.imshow(imagen_suma, cmap='gray')
plt.show()

