import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

filename = "235.jpg"
ii = Image.open(filename)    # ii tipo Image 

# Convertir la imagen a paleta de 16 colores
imagen_16 = ii.convert(mode='P', palette=Image.Palette.ADAPTIVE,
                       colors=16)

# Convertir la imagen a un array de numpy
img_16 = np.asarray(imagen_16)

# Mostrar la imagen de 16 colores
plt.imshow(img_16)
plt.colorbar()

plt.show()