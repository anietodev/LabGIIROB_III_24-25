import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# Cargar la imagen en formato RGB
filename = 'AloeVera.jpg'
imagen_rgb = Image.open(filename)

# Convertir la imagen a un array de numpy
imagen_array = np.array(imagen_rgb)

# Obtener canal verde
canal_verde = imagen_array[:, :, 1] 

# Mostrar la imagen
plt.imshow(canal_verde, cmap='gray')
plt.show()

