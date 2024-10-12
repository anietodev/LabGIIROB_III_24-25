import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import numpy as np  
import string
from PIL import Image
import math

img = Image.open('building4.jpg')  
img.size #  (640, 480)

plt.figure(figsize=(9,5)) 
imgplot = plt.imshow(np.asarray(img)) 
plt.colorbar()

# Desplazamiento de 1000 en x e y
T_pos1000 = np.array([   
    [1, 0, 1000], 
    [0, 1, 1000], 
    [0, 0, 1]])

# Escalado de 2 en x e y
T_scale = np.array([   
    [2, 0, 0], 
    [0, 2, 0], 
    [0, 0, 1]])

# Obtener la matriz de transformaciones T y su inversa
T = T_pos1000 @ T_scale
T_inv = np.linalg.inv(T) # Image.transform uses the inverse transform matrix 

img_transformed = img.transform((2000, 2000), Image.Transform.AFFINE, data=T_inv.flatten()[:6] ,resample=Image.NEAREST) 
plt.figure(figsize=(5, 9))   
plt.imshow(np.asarray(img_transformed)) 
 
plt.show()  