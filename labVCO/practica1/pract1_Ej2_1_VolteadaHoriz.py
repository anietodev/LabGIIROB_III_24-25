import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# Cargar la imagen
filename = "azulejo2.tif"
ii = Image.open(filename)

# Voltear horizontalmente
imagen_flip_horizontal = ii.transpose(Image.FLIP_LEFT_RIGHT)

# Mostrar las imágenes
plt.imshow(np.asarray(imagen_flip_horizontal))
plt.show()


