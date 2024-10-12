#!/usr/bin/env python
# coding: utf-8

import paho.mqtt.client as mqtt 
import tkinter as tk
import threading
import random
import time
import json

WINDOW_SIZE = 50
ROBOT_SIZE = 10


class Robot(threading.Thread):
    def __init__(self, canvas, robot_id, name, color, start_pos, target_pos):
        super().__init__()
        self.canvas = canvas
        self.robot_id = robot_id
        self.name = name
        self.color = color
        self.current_pos = start_pos
        self.target_pos = target_pos
        self.robot_size = ROBOT_SIZE
        self._stop_event = threading.Event()
        
    # Metodo run: Define la lógica de movimiento del robot desde su posición 
    # actual hacia su objetivo. Este método corre en un hilo separado para cada robot
    def run(self):
        print(f"{self.name} ({self.color}) - Iniciando en posición {self.current_pos} con objetivo {self.target_pos}")
        
        # El robot se representa como un círculo en el canvas
        self.robot_shape = self.canvas.create_oval(
            self.current_pos[0] * self.robot_size, self.current_pos[1] * self.robot_size, 
            (self.current_pos[0] + 1) *  self.robot_size, (self.current_pos[1] + 1) * self.robot_size,
            fill=self.color)
        
        # Representamos el objetivo
        self.target_shape = self.canvas.create_rectangle(
            self.target_pos[0] * self.robot_size, self.target_pos[1] * self.robot_size, 
            (self.target_pos[0] + 1) *  self.robot_size, (self.target_pos[1] + 1) * self.robot_size,
            fill=self.color)

        while self.current_pos != self.target_pos and not self._stop_event.is_set():
            self.move_towards_target()
            self.update_position_on_canvas()
            time.sleep(0.5)  # Pausa para simular el movimiento
            
        if not self._stop_event.is_set():
            print(f"{self.name} ({self.color}) - Ha llegado a la posición {self.target_pos}!")

    # Metodo move_towards_target: Mueve al robot un paso en la dirección del 
    # objetivo, modificando las coordenadas en los ejes X e Y
    def move_towards_target(self):
        # Mover en el eje X
        if self.current_pos[0] < self.target_pos[0]:
            self.current_pos[0] += 1
        elif self.current_pos[0] > self.target_pos[0]:
            self.current_pos[0] -= 1

        # Mover en el eje Y
        if self.current_pos[1] < self.target_pos[1]:
            self.current_pos[1] += 1
        elif self.current_pos[1] > self.target_pos[1]:
            self.current_pos[1] -= 1

    # Método update_position_on_canvas: Actualiza visualmente la posición 
    # del robot en el lienzo
    def update_position_on_canvas(self):
        # Actualizar la posición del robot en el canvas
        self.canvas.coords(
            self.robot_shape,
            self.current_pos[0] * self.robot_size, self.current_pos[1] * self.robot_size,
            (self.current_pos[0] + 1) * self.robot_size, (self.current_pos[1] + 1) * self.robot_size)

    # Método stop: Detiene el movimiento del robot cuando es llamado
    def stop(self):
        self._stop_event.set()

class RobotSimulatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Robots")

        # Crear el canvas donde los robots se moverán
        self.canvas = tk.Canvas(self.root, width=ROBOT_SIZE*WINDOW_SIZE, height=ROBOT_SIZE*WINDOW_SIZE)
        self.canvas.pack()

        # Botón para iniciar la simulación
        self.start_button = tk.Button(self.root, text="Iniciar Simulación", command=self.start_simulation)
        self.start_button.pack(pady=10)

        # Crear los robots y mostrar su posición inicial
        self.robots = [
            Robot(self.canvas, 1, "Robot1", "red", [1, 1], [15, 5]),
            Robot(self.canvas, 2, "Robot2", "green", [48, 1], [20, 30]),
            Robot(self.canvas, 3, "Robot3", "blue", [1, 48], [40, 40])
        ]
        self.display_initial_positions()
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

    def display_initial_positions(self):
        # Dibujar los robots en su posición inicial (sin que se muevan aún)
        for robot in self.robots:
            robot.robot_shape = self.canvas.create_oval(
                robot.current_pos[0] * robot.robot_size, robot.current_pos[1] * robot.robot_size,
                (robot.current_pos[0] + 1) * robot.robot_size, (robot.current_pos[1] + 1) * robot.robot_size,
                fill=robot.color)

    def start_simulation(self):
        # Eliminar las formas iniciales del canvas
        for robot in self.robots:
            self.canvas.delete(robot.robot_shape)
        # Iniciar los threads de los robots para que empiecen a moverse
        for robot in self.robots:
            robot.start()
        # Deshabilitar el boton para que solo se pueda hacer una simulacion
        self.start_button["state"] = "disabled"
    
    def stop_simulation(self):
        # Detener todos los robots (opcional)
        for robot in self.robots:
            robot.stop()

    def on_closing(self):
        # Detener la simulación y cerrar la ventana
        self.stop_simulation()
        self.root.destroy()


# Crear la ventana principal y ejecutar el simulador
root = tk.Tk()
app = RobotSimulatorApp(root)
root.mainloop()


## End of file ##