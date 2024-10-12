import cv2
import matplotlib.pyplot as plt

# Cargar la imagen
img_bgr = cv2.imread('AloeVera.jpg')

# Convertir a formato Lab
img_lab = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2LAB)

# Separar los tres canales (L*, a*, b*)
L = img_lab[:, :, 0]  
a = img_lab[:, :, 1]  
b = img_lab[:, :, 2]  

plt.figure(figsize=(15, 5))

# Mostrar el canal L*
plt.subplot(131)
plt.imshow(L, cmap='gray')
plt.title('L* (Luminosidad)')
plt.axis('off')

# Mostrar el canal a*
plt.subplot(132)
plt.imshow(a, cmap='gray')
plt.title('a* (verde-rojo)')
plt.axis('off')

# Mostrar el canal b*
plt.subplot(133)
plt.imshow(b, cmap='gray')
plt.title('b* (azul-amarillo)')
plt.axis('off')

plt.show()
