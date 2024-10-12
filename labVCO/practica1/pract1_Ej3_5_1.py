import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# Cargar la imagen 'cameraman.tif' en escala de grises
imagen_cameraman = Image.open('cameraman.tif').convert('L')

# Redimensionar la imagen a 256x256
imagen_cameraman_resized = imagen_cameraman.resize((256, 256))

# Convertir la imagen a un array de numpy (esto será Z)
Z = np.array(imagen_cameraman_resized)

# Crear una malla de coordenadas (X, Y) usando numpy.meshgrid
x = np.arange(0, Z.shape[1])  # Coordenadas x
y = np.arange(0, Z.shape[0])  # Coordenadas y
X, Y = np.meshgrid(x, y)      # Crear la malla

# Graficar la superficie usando plt.contourf
plt.figure(figsize=(8, 6))
contour = plt.contourf(X, Y, Z, cmap='gray')  # Usar Z para definir el color
plt.title('Superficie de la imagen Cameraman (Colores basados en Z)')
plt.colorbar(contour)  # Agregar barra de color
plt.show()
