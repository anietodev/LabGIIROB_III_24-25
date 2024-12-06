import cv2 
import numpy as np 
import tkinter as tk 
from tkinter import filedialog 
import os

# Función para convertir etiquetas a una imagen coloreada
def label2rgb(label_img):
    label_hue = np.uint8(179 * (label_img) / np.max(label_img))  # Normalizar y mapear a rango HSV
    blank_ch = 255 * np.ones_like(label_hue)  # Canal en blanco para saturación y valor
    labeled_img = cv2.merge([label_hue, blank_ch, blank_ch])  # Fusionar canales
    # Convertir a BGR
    labeled_img = cv2.cvtColor(labeled_img, cv2.COLOR_HSV2BGR)
    # Poner el fondo a negro (etiqueta 0)
    labeled_img[label_img == 0] = 0
    return labeled_img

# Nombres de ventanas
window_name = 'Original image' 
window_filtered_name = 'Filtered objects'
window_labels_name = 'Colored Labels'

# Crear ventanas
cv2.namedWindow(window_name, flags=cv2.WINDOW_NORMAL | cv2.WINDOW_KEEPRATIO) 
cv2.namedWindow(window_filtered_name, flags=cv2.WINDOW_NORMAL | cv2.WINDOW_KEEPRATIO) 
cv2.namedWindow(window_labels_name, flags=cv2.WINDOW_NORMAL | cv2.WINDOW_KEEPRATIO)

# Parámetros
areaMinima = 500
connectivity = 8
umbral = 155
folders = './output1/'

# Selección de carpeta
folder_name = filedialog.askdirectory(initialdir=folders) 
f2Name = folder_name + '/' 
list_files = os.scandir(f2Name)

for ent in list_files:  
    if ent.is_file() and ent.name.endswith('.jpg'): 
        filename = f2Name + ent.name 
        img = cv2.imread(filename) 
        gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY) 

        # Aplicar umbral
        threshold = cv2.threshold(gray_img, umbral, 255, cv2.THRESH_BINARY_INV)[1]  
        
        # Conectar componentes
        analysis = cv2.connectedComponentsWithStats(threshold, connectivity, cv2.CV_32S) 
        (totalLabels, label_ids, values, centroids) = analysis 

        # Crear imagen para objetos filtrados
        output = np.zeros(gray_img.shape, dtype="uint8") 

        for i in range(1, totalLabels):  # Para todos los objetos encontrados
            # Área de los componentes
            area = values[i, cv2.CC_STAT_AREA]  
            if area > areaMinima:   # Filtrado por área mínima
                componentMask = (label_ids == i).astype("uint8") * 255 
                output = cv2.bitwise_or(output, componentMask)

                # Coordenadas del Bounding Box
                x = values[i, cv2.CC_STAT_LEFT]
                y = values[i, cv2.CC_STAT_TOP]
                w = values[i, cv2.CC_STAT_WIDTH]
                h = values[i, cv2.CC_STAT_HEIGHT]

                # Dibujar rectángulo en la imagen original
                start_point = (x, y)
                end_point = (x + w, y + h)
                color_box = (255, 255, 0)  # Azul claro
                thickness_box = 10  # Grosor del rectángulo
                cv2.rectangle(img, start_point, end_point, color_box, thickness_box)

                # Dibujar el centroide
                center_x, center_y = int(centroids[i][0]), int(centroids[i][1])
                center_coord = (center_x, center_y)
                color_circle = (255, 255, 0)  # Amarillo
                radius = 4  # Radio del círculo
                thickness_circle = 5  # Grosor del borde del círculo
                cv2.circle(img, center_coord, radius, color_circle, thickness_circle)

        # Crear la imagen de etiquetas coloreadas
        colored_labels = label2rgb(label_ids)
        
        # Mostrar imágenes
        cv2.imshow(window_name, img) 
        cv2.imshow(window_filtered_name, output) 
        cv2.imshow(window_labels_name, colored_labels)
        
        key = cv2.waitKey(0) 
        if key == ord('q') or key == 27:  # 'q' o ESC para acabar
            break 

# Cerrar ventanas
cv2.destroyAllWindows()
