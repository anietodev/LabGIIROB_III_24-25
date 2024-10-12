import cv2
import matplotlib.pyplot as plt

# Cargar la imagen 
img_bgr = cv2.imread('AloeVera.jpg')

# Convertir a formato HSV
img_hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)

# Separar los tres canales (H, S, V)
H = img_hsv[:, :, 0]  
S = img_hsv[:, :, 1]  
V = img_hsv[:, :, 2]  

plt.figure(figsize=(15, 5))

# Mostrar el canal Hue
plt.subplot(131)
plt.imshow(H, cmap='gray')
plt.title('H (Tono)')
plt.axis('off')

# Mostrar el canal Saturation
plt.subplot(132)
plt.imshow(S, cmap='gray')
plt.title('S (Intensidad )')
plt.axis('off')

# Mostrar el canal Value
plt.subplot(133)
plt.imshow(V, cmap='gray')
plt.title('V (Brillo)')
plt.axis('off')

plt.show()
