import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# Cargar la imagen
filename = "azulejo2.tif"
ii = Image.open(filename)

# Aplicar distintas transformaciones a la imagen
# 1. Redimensionar (escala)
imagen_redimensionada = ii.resize((ii.width // 2, ii.height // 2))

# 2. Rotar la imagen 45 grados
imagen_rotada = ii.rotate(45)

# 3. Voltear horizontalmente
imagen_flip_horizontal = ii.transpose(Image.FLIP_LEFT_RIGHT)

# Mostrar las imágenes originales y transformadas
plt.figure(figsize=(12, 12))

# Imagen original
plt.subplot(3, 2, 1)
plt.imshow(np.asarray(ii))
plt.title('Imagen original')
plt.axis('off')

# Imagen redimensionada
plt.subplot(3, 2, 2)
plt.imshow(np.asarray(imagen_redimensionada))
plt.title('Imagen redimensionada')
plt.axis('off')

# Imagen rotada
plt.subplot(3, 2, 3)
plt.imshow(np.asarray(imagen_rotada))
plt.title('Imagen rotada 45°')
plt.axis('off')

# Imagen con volteo horizontal
plt.subplot(3, 2, 4)
plt.imshow(np.asarray(imagen_flip_horizontal))
plt.title('Volteo horizontal')
plt.axis('off')

# Mostrar las imágenes
plt.tight_layout()
plt.show()
