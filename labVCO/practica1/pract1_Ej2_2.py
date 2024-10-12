import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# Cargar la imagen
filename = "azulejo2.tif"
ii = Image.open(filename)

# Convertir a escala de grises
imagen_grises = ii.convert("L")

# Mostrar la imagen
plt.imshow(np.asarray(imagen_grises), cmap='gray')
plt.show()



