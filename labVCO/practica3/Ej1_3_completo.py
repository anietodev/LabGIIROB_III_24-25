import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# Cargar la imagen
img = np.asarray(Image.open('building4.jpg'))

# Calcular histogramas para cada canal de color (r, g, b)
hr, edges_r = np.histogram(img[:,:,0], 256)
hg, edges_g = np.histogram(img[:,:,1], 256)
hb, edges_b = np.histogram(img[:,:,2], 256)

# Crear los subplots: uno para la imagen y otro para los histogramas
fig, axs = plt.subplots(1, 2, figsize=(12, 4))  # Dos subplots en horizontal

# Histograma de colores en el segundo subplot (derecha)
axs[1].stairs(hr, edges_r, label='Red', color='r')
axs[1].stairs(hg, edges_g, label='Green', color='g')
axs[1].stairs(hb, edges_b, label='Blue', color='b')
axs[1].set_title("RGB Histograms")
axs[1].legend()

# Mostrar la imagen en el primer subplot (izquierda)
axs[0].imshow(img)
axs[0].set_title("Image")

# Mostrar el gráfico
plt.tight_layout()
plt.show()
