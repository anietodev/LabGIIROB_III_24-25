import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from mpl_toolkits.mplot3d import Axes3D


# Cargar la imagen 'cameraman.tif' en escala de grises
imagen_cameraman = Image.open('cameraman.tif').convert('L')

# Redimensionar la imagen a 256x256
imagen_cameraman_resized = imagen_cameraman.resize((256, 256))

# Create a 2D array (image)
image = np.array(imagen_cameraman_resized)

# Create a meshgrid for the x and y coordinates
x = np.arange(image.shape[1])
y = np.arange(image.shape[0])
x, y = np.meshgrid(x, y)

# Create a figure and a 3D axis
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

# Plot the surface
ax.plot_surface(x, y, image, cmap='viridis')

# Add labels
ax.set_xlabel('X axis')
ax.set_ylabel('Y axis')
ax.set_zlabel('Intensity')

plt.show()
