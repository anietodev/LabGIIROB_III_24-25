import cv2
import numpy as np
import matplotlib.pyplot as plt

def myAdaptiveThresholds(image, block_size=11, c=2, k=-0.2):
    """
    Aplica umbralización local utilizando los métodos Media, Gaussiano, MidGrey y Niblack.

    :param image: Imagen en escala de grises.
    :param block_size: Tamaño del vecindario utilizado para calcular el umbral local (debe ser impar).
    :param c: Constante que se resta del valor calculado para el umbral en Media y Gaussiano.
    :param k: Factor utilizado en el método Niblack.
    :return: Diccionario con resultados de Media, Gaussiano, MidGrey y Niblack.
    """
    # Umbralización adaptativa por Media
    adaptive_mean = cv2.adaptiveThreshold(image, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                          cv2.THRESH_BINARY, block_size, c)

    # Umbralización adaptativa Gaussiana
    adaptive_gaussian = cv2.adaptiveThreshold(image, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                              cv2.THRESH_BINARY, block_size, c)

    # Método MidGrey
    kernel = np.ones((block_size, block_size), dtype=np.float32) / (block_size ** 2)
    local_mean = cv2.filter2D(image, -1, kernel)
    local_min = cv2.erode(image, cv2.getStructuringElement(cv2.MORPH_RECT, (block_size, block_size)))
    local_max = cv2.dilate(image, cv2.getStructuringElement(cv2.MORPH_RECT, (block_size, block_size)))
    midgrey = ((local_max + local_min) / 2).astype(np.uint8)
    midgrey_thresh = cv2.threshold(image, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]
    midgrey_thresh = np.where(image >= midgrey, 255, 0).astype(np.uint8)

    # Método Niblack
    mean = cv2.boxFilter(image, cv2.CV_32F, (block_size, block_size))
    sqmean = cv2.boxFilter(image ** 2, cv2.CV_32F, (block_size, block_size))
    stdev = np.sqrt(np.clip(sqmean - mean ** 2, 0, None))  # Solución para evitar valores negativos
    niblack_thresh = (mean + k * stdev)
    niblack = np.where(image >= niblack_thresh, 255, 0).astype(np.uint8)
    
    return {
        'Media': adaptive_mean,
        'Gaussiano': adaptive_gaussian,
        'MidGrey': midgrey_thresh,
        'Niblack': niblack
    }

# Cargar imágenes en escala de grises
img1 = cv2.imread('baraja_poker1/0000.jpg', cv2.IMREAD_GRAYSCALE)
img2 = cv2.imread('baraja_poker1/0002.jpg', cv2.IMREAD_GRAYSCALE)
img3 = cv2.imread('baraja_poker1/20210315_125126.jpg', cv2.IMREAD_GRAYSCALE)

# Aplicar umbralización local con los métodos Media, Gaussiano, MidGrey y Niblack
results1 = myAdaptiveThresholds(img1)
results2 = myAdaptiveThresholds(img2)
results3 = myAdaptiveThresholds(img3)

# Crear títulos para las imágenes
titles = ['Imagen Original', 'Media', 'Gaussiano', 'MidGrey', 'Niblack']

# Crear lista de imágenes para visualización
images1 = [img1, results1['Media'], results1['Gaussiano'], results1['MidGrey'], results1['Niblack']]
images2 = [img2, results2['Media'], results2['Gaussiano'], results2['MidGrey'], results2['Niblack']]
images3 = [img3, results3['Media'], results3['Gaussiano'], results3['MidGrey'], results3['Niblack']]

# Mostrar las imágenes
plt.figure(figsize=(15, 12))

for i, (img_set, img_title) in enumerate(zip([images1, images2, images3], ['Imagen 1', 'Imagen 2', 'Imagen 3'])):
    for j in range(5):
        plt.subplot(3, 5, i * 5 + j + 1)
        plt.imshow(img_set[j], 'gray', vmin=0, vmax=255)
        if i == 0:
            plt.title(titles[j])
        plt.xticks([]), plt.yticks([])

plt.tight_layout()
plt.show()
