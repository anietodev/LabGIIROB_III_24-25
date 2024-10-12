import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

filename = "azulejo2.tif"
ii = Image.open(filename)    # ii tipo Image 

# Obtener todos los colores de la imagen
colors = ii.getcolors(maxcolors=1000000) 

print(f"Colores: {len(colors)}")

# Convertir la imagen a array
img = np.asarray(ii)

# Mostrar la imagen
plt.imshow(img)
plt.colorbar()
plt.show()


