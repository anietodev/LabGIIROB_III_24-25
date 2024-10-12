import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from mpl_toolkits.mplot3d import Axes3D

# Cargar la imagen 'cameraman.tif' en escala de grises
imagen_cameraman = Image.open('cameraman.tif').convert('L')

# Redimensionar la imagen a 256x256
imagen_cameraman_resized = imagen_cameraman.resize((256, 256))

# Convertir la imagen a un array de numpy
Z = np.array(imagen_cameraman_resized)

# Crear una malla de coordenadas (X, Y) 
x = np.arange(0, Z.shape[1])  # Coordenadas x
y = np.arange(0, Z.shape[0])  # Coordenadas y
X, Y = np.meshgrid(x, y)      # Crear la malla

# Crear la figura
fig = plt.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')

# Graficar la superficie 3D
ax.plot_surface(X, Y, Z, cmap='gray', edgecolor='none')

# Ajustar etiquetas
ax.set_title('Superficie 3D de la imagen Cameraman')
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')

# Mostrar el gráfico
plt.show()
