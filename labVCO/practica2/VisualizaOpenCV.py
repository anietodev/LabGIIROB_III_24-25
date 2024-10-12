import cv2  
import numpy as np 
import matplotlib.pyplot as plt

src = cv2.imread('building4.jpg') 
dst = cv2.resize(src, (256, 256), interpolation=cv2.INTER_CUBIC) 

# Conversion de formato de color BGR a RGB
src = cv2.cvtColor(src, cv2.COLOR_BGR2RGB)
dst = cv2.cvtColor(dst, cv2.COLOR_BGR2RGB)

# Visualizacion en ventanas separadas
#cv2.imshow('Imagen original', src) 
#cv2.imshow('Imagen escalada', dst)

# Visualización en matplotlib.pyplot 
plt.subplot(121),plt.imshow(src),plt.title('Input')        
plt.subplot(122),plt.imshow(dst),plt.title('Output') 
plt.show()

cv2.waitKey(0) 
cv2.destroyAllWindows()