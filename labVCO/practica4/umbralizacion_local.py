import cv2
import matplotlib.pyplot as plt

def myAdaptiveThresholds(image, block_size=11, c=2):
    """
    Aplica umbralizacion local utilizando los metodos de Media y Gaussiano

    :param image: Imagen en escala de grises
    :param block_size: Tamanyo del area de vecindad: 3,5,7,11... 
    :param c: Constante a restar del valor calculado
    :return: Umbralizacion por Media y Gaussiano
    """
    # Umbralización adaptativa por Media
    adaptive_mean = cv2.adaptiveThreshold(image, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                          cv2.THRESH_BINARY, block_size, c)
    # Umbralización adaptativa Gaussiana
    adaptive_gaussian = cv2.adaptiveThreshold(image, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                              cv2.THRESH_BINARY, block_size, c)
    return adaptive_mean, adaptive_gaussian

# Cargar imagenes en escala de grises
img1 = cv2.imread('baraja_poker1/0000.jpg', cv2.IMREAD_GRAYSCALE)
img2 = cv2.imread('baraja_poker1/0002.jpg', cv2.IMREAD_GRAYSCALE)
img3 = cv2.imread('baraja_poker1/20210315_125126.jpg', cv2.IMREAD_GRAYSCALE)

# Aplicar umbralizacion local con los metodos Media y Gaussiano
adaptive_mean1, adaptive_gaussian1 = myAdaptiveThresholds(img1)
adaptive_mean2, adaptive_gaussian2 = myAdaptiveThresholds(img2)
adaptive_mean3, adaptive_gaussian3 = myAdaptiveThresholds(img3)

# Crear titulos para las imagenes
titles = ['Imagen1', 'Imagen2', 'Imagen3', 
          'Media', 'Media', 'Media',
          'Gaussiano', 'Gaussiano', 'Gaussiano']

# Crear lista de imagenes 
images = [img1, img2, img3,
          adaptive_mean1, adaptive_mean2, adaptive_mean3,
          adaptive_gaussian1, adaptive_gaussian2, adaptive_gaussian3]

# Mostrar las imagenes
plt.figure(figsize=(10, 8))
for i in range(9):
    plt.subplot(3, 3, i+1)
    plt.imshow(images[i], 'gray', vmin=0, vmax=255)
    plt.title(titles[i])
    plt.xticks([]), plt.yticks([])

plt.tight_layout()
plt.show()