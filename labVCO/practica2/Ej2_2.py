# Python program to print nXn
# checkerboard pattern using numpy
 
import matplotlib.pyplot as plt
import numpy as np  
import string
from PIL import Image
import math


# function to return a Checkerboard graylevel image of n x n squares each of size 'sz'
def checkboard(grid= 10, square_size = 10):
     
    print("Checkerboard pattern:")
 
    # create a n * n matrix
    x = np.zeros((grid, grid), dtype = np.uint8)
 
    # fill with 255 the alternate rows and columns
    x[1::2, ::2] = 255
    x[::2, 1::2] = 255
    
    sz = grid * square_size 
    size = (sz,sz)
    img = Image.fromarray(x, mode='L')
    img_res = img.resize(size, resample=Image.Resampling.NEAREST)
    return img_res

# Main code

img =checkboard(10,20)   # 10 x 10 squares of 20x20 pixels
plt.figure(figsize=(9,5))

# Desplazamiento de 1000 en x e y
T = np.array([   
    [1, 0, 100], 
    [0, 1, 50], 
    [0, 0, 1]])

# Rotar angulo Theta = 30º
angle = 30 
sen = math.sin(math.radians(angle)) 
cos = math.cos(math.radians(angle)) 
R = np.array([   
    [cos, -sen, 0], 
    [sen, cos, 0], 
    [0, 0, 1]]) 

# Obtener la matriz de transformaciones T y R y sus inversas
T_inv = np.linalg.inv(T) # Image.transform uses the inverse transform matrix 
R_inv = np.linalg.inv(R)
# Obtener la imagen transformada
img_transformed_T = img.transform((400, 400), Image.Transform.AFFINE, data=T_inv.flatten()[:6] ,resample=Image.NEAREST)
img_transformed_R = img.transform((400, 400), Image.Transform.AFFINE, data=R_inv.flatten()[:6] ,resample=Image.NEAREST)      

# Mostrar imagenes
plt.subplot(121)
plt.imshow(img_transformed_T)
plt.subplot(122)
plt.imshow(img_transformed_R)

plt.show()

img.save('checkerboard.jpg')
