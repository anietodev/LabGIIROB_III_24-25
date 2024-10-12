import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# Cargar la imagen
filename = "azulejo2.tif"
ii = Image.open(filename)

# Redimensionar la escala de la imagen
imagen_redimensionada = ii.resize((ii.width // 2, ii.height // 2))

# Mostrar la imagen
plt.imshow(np.asarray(imagen_redimensionada))
plt.show()

