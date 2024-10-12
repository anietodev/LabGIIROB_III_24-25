import cv2
import matplotlib.pyplot as plt

# Cargar la imagen
img_bgr = cv2.imread('AloeVera.jpg')

# Convertir a formato RGB
img_rgb = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2RGB)

# Separar los tres canales (R, G, B)
R = img_rgb[:, :, 0]  
G = img_rgb[:, :, 1]  
B = img_rgb[:, :, 2]  

plt.figure(figsize=(15, 5))

# Mostrar la imagen R
plt.subplot(131)
plt.imshow(R, cmap = 'gray')
plt.title('Canal R')
plt.axis('off')

# Mostrar la imagen G
plt.subplot(132)
plt.imshow(G, cmap = 'gray')
plt.title('Canal G')
plt.axis('off')

# Mostrar la imagen B
plt.subplot(133)
plt.imshow(B, cmap = 'gray')
plt.title('Canal B')
plt.axis('off')

plt.show()
