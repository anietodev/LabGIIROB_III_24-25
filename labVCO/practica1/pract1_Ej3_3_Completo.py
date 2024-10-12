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

# Realizar operaciones aritméticas
# 1. Suma de imágenes
imagen_suma = img_cameraman_array + img_moon_array
imagen_suma = np.clip(imagen_suma, 0, 255)  # Asegurarse de que los valores estén en el rango 0-255

# 2. Resta de imágenes
imagen_resta = img_cameraman_array - img_moon_array
imagen_resta = np.clip(imagen_resta, 0, 255)  # Asegurarse de que los valores estén en el rango 0-255

# 3. Multiplicación de imágenes (elemento a elemento)
imagen_multiplicacion = img_cameraman_array * img_moon_array
imagen_multiplicacion = np.clip(imagen_multiplicacion, 0, 255)

# 4. Promedio de imágenes
imagen_promedio = (img_cameraman_array + img_moon_array) / 2
imagen_promedio = np.clip(imagen_promedio, 0, 255)

# Mostrar los resultados
plt.figure(figsize=(10, 8))

# Imagen original 'Cameraman'
plt.subplot(2, 3, 1)
plt.imshow(img_cameraman_array, cmap='gray')
plt.title('Cameraman (256x256)')
plt.axis('off')

# Imagen original 'Moon'
plt.subplot(2, 3, 2)
plt.imshow(img_moon_array, cmap='gray')
plt.title('Moon (256x256)')
plt.axis('off')

# Suma de imágenes
plt.subplot(2, 3, 3)
plt.imshow(imagen_suma, cmap='gray')
plt.title('Suma de imágenes')
plt.axis('off')

# Resta de imágenes
plt.subplot(2, 3, 4)
plt.imshow(imagen_resta, cmap='gray')
plt.title('Resta de imágenes')
plt.axis('off')

# Multiplicación de imágenes
plt.subplot(2, 3, 5)
plt.imshow(imagen_multiplicacion, cmap='gray')
plt.title('Multiplicación de imágenes')
plt.axis('off')

# Promedio de imágenes
plt.subplot(2, 3, 6)
plt.imshow(imagen_promedio, cmap='gray')
plt.title('Promedio de imágenes')
plt.axis('off')

plt.tight_layout()
plt.show()
