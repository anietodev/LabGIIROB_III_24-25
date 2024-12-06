from __future__ import print_function
import cv2 
import argparse
import os 
import tkinter as tk
from tkinter import filedialog
import numpy as np

# Parámetros iniciales
max_value = 255
max_value_H = 360//2
low_H = 45
low_S = 23
low_V = 0
high_H = 120
high_S = max_value
high_V = max_value

# Nombres de las ventanas
window_name = 'Original image'
window_thresholded = 'Thresholded result'
low_H_name = 'Low H'
low_S_name = 'Low S'
low_V_name = 'Low V'
high_H_name = 'High H'
high_S_name = 'High S'
high_V_name = 'High V'

# Callbacks para los trackbars
def on_low_H_thresh_trackbar(val):
    global low_H, high_H
    low_H = val
    low_H = min(high_H-1, low_H)
    cv2.setTrackbarPos(low_H_name, window_thresholded, low_H)

def on_high_H_thresh_trackbar(val):
    global low_H, high_H
    high_H = val
    high_H = max(high_H, low_H+1)
    cv2.setTrackbarPos(high_H_name, window_thresholded, high_H)

def on_low_S_thresh_trackbar(val):
    global low_S, high_S
    low_S = val
    low_S = min(high_S-1, low_S)
    cv2.setTrackbarPos(low_S_name, window_thresholded, low_S)

def on_high_S_thresh_trackbar(val):
    global low_S, high_S
    high_S = val
    high_S = max(high_S, low_S+1)
    cv2.setTrackbarPos(high_S_name, window_thresholded, high_S)

def on_low_V_thresh_trackbar(val):
    global low_V, high_V
    low_V = val
    low_V = min(high_V-1, low_V)
    cv2.setTrackbarPos(low_V_name, window_thresholded, low_V)

def on_high_V_thresh_trackbar(val):
    global low_V, high_V
    high_V = val
    high_V = max(high_V, low_V+1)
    cv2.setTrackbarPos(high_V_name, window_thresholded, high_V)

# Crear ventanas y trackbars
cv2.namedWindow(window_name, flags=cv2.WINDOW_NORMAL | cv2.WINDOW_KEEPRATIO | cv2.WINDOW_GUI_EXPANDED)
cv2.namedWindow(window_thresholded, flags=cv2.WINDOW_NORMAL | cv2.WINDOW_KEEPRATIO)

cv2.createTrackbar(low_H_name, window_thresholded, low_H, max_value_H, on_low_H_thresh_trackbar)
cv2.createTrackbar(high_H_name, window_thresholded, high_H, max_value_H, on_high_H_thresh_trackbar)
cv2.createTrackbar(low_S_name, window_thresholded, low_S, max_value, on_low_S_thresh_trackbar)
cv2.createTrackbar(high_S_name, window_thresholded, high_S, max_value, on_high_S_thresh_trackbar)
cv2.createTrackbar(low_V_name, window_thresholded, low_V, max_value, on_low_V_thresh_trackbar)
cv2.createTrackbar(high_V_name, window_thresholded, high_V, max_value, on_high_V_thresh_trackbar)

# Seleccionar carpeta
folders = './output1/'
folder_name = filedialog.askdirectory(initialdir=folders)

f2Name = folder_name + '/'
list_files = os.scandir(f2Name)

for ent in list_files:
    if ent.is_file() and ent.name.endswith('.jpg'):
        filename = f2Name + ent.name
        frame = cv2.imread(filename)
        cv2.imshow(window_name, frame)
        
        # Convertir imagen de BGR a HSV
        frame_HSV = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        
        key = -1
        while key == -1:
            key = cv2.pollKey()
            
            # Aplicar umbralización por rangos de HSV
            frame_threshold = cv2.inRange(frame_HSV, 
                                          (low_H, low_S, low_V), 
                                          (high_H, high_S, high_V))
            
            cv2.imshow(window_thresholded, frame_threshold)
        
        # Salir si se presiona 'q' o ESC
        if key == ord('q') or key == 27:
            break

# Cerrar ventanas
cv2.destroyWindow(window_name)
cv2.destroyWindow(window_thresholded)
