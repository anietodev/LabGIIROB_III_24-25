import cv2
import numpy as np

# Función para capturar los clics del mouse
def ginput(window_name, img, num_points):
    points = []

    def select_point(event, x, y, flags, param):
        if event == cv2.EVENT_LBUTTONDOWN:
            # Almacena las coordenadas de los puntos seleccionados
            points.append((x, y))
            print(f'Punto seleccionado: ({x}, {y})')
            # Dibuja un pequeño círculo en el punto seleccionado
            cv2.circle(img, (x, y), 5, (0, 255, 0), -1)
            cv2.imshow(window_name, img)

    # Muestra la imagen y configura el callback del mouse
    cv2.imshow(window_name, img)
    cv2.setMouseCallback(window_name, select_point)

    # Espera hasta que se seleccionen los puntos necesarios
    while len(points) < num_points:
        cv2.waitKey(1)

    return np.array(points, dtype=np.float32)

# Lectura de la imagen
img = cv2.imread('building5.jpg')

# Verificación de si la imagen se leyó correctamente
if img is None:
    print("Error al cargar la imagen")
else:
    # Mostrar la imagen y permitir seleccionar 4 puntos
    pts = ginput('image', img, 4)

    # Imprimir los puntos seleccionados
    print("Puntos seleccionados: ", pts)

    # Definir los puntos de salida para la transformación
    outs = [[0,0], [200,0], [200,200], [0,200]] 
    outs = np.array(outs,np.float32)
    print(outs)
    
    # Obtener la matriz de transformación
    M = cv2.getPerspectiveTransform(pts, outs)
    print("Matriz de transformación: \n", M)

    # Aplicar la transformación
    warped = cv2.warpPerspective(img, M, (200, 200))

    # Mostrar la imagen transformada
    cv2.imshow("Imagen transformada", warped)

    # Esperar a que se presione una tecla y cerrar las ventanas
    cv2.waitKey(0)
    cv2.destroyAllWindows()
