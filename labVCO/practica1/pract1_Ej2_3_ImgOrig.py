import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# Cargar la imagen en formato RGB
filename = 'AloeVera.jpg'
imagen_rgb = Image.open(filename)

# Convertir la imagen a un array de numpy
imagen_array = np.array(imagen_rgb)

# Mostrar la imagen
plt.imshow(imagen_rgb)
plt.show()

