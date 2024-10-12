import matplotlib.pyplot as plt
from PIL import Image

# Cargar la imagen
imagen_cameraman = Image.open('cameraman.tif')

# Redimensionar imagen a 256x256
imagen_cameraman_resized = imagen_cameraman.resize((256, 256))

# Mostrar la imagen
plt.imshow(imagen_cameraman_resized, cmap='gray')
plt.show()

