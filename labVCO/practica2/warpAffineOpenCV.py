import cv2 
import numpy as np

src = cv2.imread('building4.jpg')

# Obtener imagen escalada x2 y desplazada (100, 50)
rows, cols = src.shape[:2] 
M = np.float32([[0.5, 0, 100], [0, 0.5, 50]]) 
dst = cv2.warpAffine(src, M, (rows + 100,  cols + 50))

# Obtener imagen rotada 10º
M = cv2.getRotationMatrix2D((cols / 2, rows / 2), 10, 1) 
dst2 = cv2.warpAffine(src, M, (cols, rows))

# Mostrar imagen original
cv2.imshow('Imagen original', src)

# Mostrar imagen trasladada y escalada 
cv2.imshow('Imagen trasladada y escalada', dst)

# Mostrar imagen rotada 
cv2.imshow('Imagen rotada', dst2)

cv2.waitKey() 
cv2.destroyAllWindows() 
