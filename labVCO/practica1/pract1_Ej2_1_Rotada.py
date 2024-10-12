import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# Cargar la imagen
filename = "azulejo2.tif"
ii = Image.open(filename)

# Rotar la imagen 45 grados
imagen_rotada = ii.rotate(45)

# Mostrar las imágenes
plt.imshow(np.asarray(imagen_rotada))
plt.show()


