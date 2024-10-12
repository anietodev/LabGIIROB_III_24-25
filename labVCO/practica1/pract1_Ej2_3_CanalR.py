import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# Cargar la imagen en formato RGB
filename = 'AloeVera.jpg'
imagen_rgb = Image.open(filename)

# Convertir la imagen a un array de numpy
imagen_array = np.array(imagen_rgb)

# Obtener canal rojo
canal_rojo = imagen_array[:, :, 0] 

# Mostrar la imagen
plt.imshow(canal_rojo, cmap='gray')
plt.show()

