import matplotlib.pyplot as plt
from PIL import Image

# Cargar las imágenes 'cameraman.tif' y 'moon.tif'
imagen_cameraman = Image.open('cameraman.tif')
imagen_moon = Image.open('moon.tif')

# Redimensionar ambas imágenes a 256x256
imagen_cameraman_resized = imagen_cameraman.resize((256, 256))
imagen_moon_resized = imagen_moon.resize((256, 256))

# Mostrar las imágenes originales y redimensionadas
plt.figure(figsize=(10, 5))

# Imagen original 'cameraman'
plt.subplot(2, 2, 1)
plt.imshow(imagen_cameraman, cmap='gray')
plt.title('Cameraman original')
plt.axis('off')

# Imagen original 'moon'
plt.subplot(2, 2, 2)
plt.imshow(imagen_moon, cmap='gray')
plt.title('Moon original')
plt.axis('off')

# Imagen redimensionada 'cameraman'
plt.subplot(2, 2, 3)
plt.imshow(imagen_cameraman_resized, cmap='gray')
plt.title('Cameraman redimensionada (256x256)')
plt.axis('off')

# Imagen redimensionada 'moon'
plt.subplot(2, 2, 4)
plt.imshow(imagen_moon_resized, cmap='gray')
plt.title('Moon redimensionada (256x256)')
plt.axis('off')

# Mostrar las imágenes
plt.tight_layout()
plt.show()
