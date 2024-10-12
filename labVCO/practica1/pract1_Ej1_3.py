import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

filename = "azulejo2.tif"
ii = Image.open(filename)    # ii tipo Image 

# Convertir la imagen a un array de numpy
img = np.asarray(ii)

# Convertir la imagen a una paleta de 16 colores
imagen_16 = ii.convert(mode='P', palette=Image.Palette.ADAPTIVE, colors=16)

# Convertir la imagen con 16 colores de nuevo a un array de numpy
img_16 = np.asarray(imagen_16)

# Mostrar la imagen original
plt.figure(figsize=(12, 6))

plt.subplot(1, 2, 1)  # 1 fila, 2 columnas, primer gráfico
plt.imshow(img)
plt.title('Imagen original')
plt.colorbar()

# Mostrar la imagen convertida a 16 colores
plt.subplot(1, 2, 2)  # 1 fila, 2 columnas, segundo gráfico
plt.imshow(img_16)
plt.title('Imagen con 16 colores')
plt.colorbar()

plt.show()


