import matplotlib.pyplot as plt
from PIL import Image

# Cargar la imagen'moon.tif'
imagen_moon = Image.open('moon.tif')

# Redimensionar imagen a 256x256
imagen_moon_resized = imagen_moon.resize((256, 256))

# Mostrar la imagen
plt.imshow(imagen_moon_resized, cmap='gray')
plt.show()

