import matplotlib.pyplot as plt 
import numpy as np 
from PIL import Image

# Cargar la imagen
img = np.asarray(Image.open('building4.jpg'))

# Calcular histogramas 
hr, edges_r = np.histogram(img[:,:,0], bins=16, density=True)
hg, edges_g = np.histogram(img[:,:,1], bins=16, density=True)
hb, edges_b = np.histogram(img[:,:,2], bins=16, density=True)

# Crear los subplots
fig, axs = plt.subplots(1, 2, figsize=(12,4)) # Dos subplots en horizontal 

# Histograma de colores
axs[1].stairs(hr, edges_r, label='Red histogram', ec='r')
axs[1].stairs(hg, edges_g, label='Green histogram', ec='g')
axs[1].stairs(hb, edges_b, label='Blue histogram', ec='b')
axs[1].set_title("Step Histograms") 
axs[1].legend() 

# Mostrar la imagen y los histogramas
plt.sca(axs[0])   # Para poner en el subplot izquierdo la imagen  
plt.imshow(img)

plt.show() 
