"""
 * File: sim_robotsBasico_2
 
 * Description: Este programa simula el movimiento de varios robots en una ventana grafica
 
"""

# ---------------------------------------------------------------
# LIBRERIAS
# ---------------------------------------------------------------

import paho.mqtt.client as mqtt
import tkinter as tk
import threading
import time
import json


# ---------------------------------------------------------------
# GLOBALES
# ---------------------------------------------------------------

WINDOW_SIZE = 50
ROBOT_SIZE = 10

# Configurar el cliente MQTT
mqtt_broker = "localhost"
mqtt_port = 1883

# ---------------------------------------------------------------
# CLASES
# ---------------------------------------------------------------

# Clase Robot
class Robot(threading.Thread):
    def __init__(self, canvas, robot_id, name, color, start_pos):
        super().__init__()
        self.canvas = canvas
        self.robot_id = robot_id
        self.name = name
        self.color = color
        self.current_pos = start_pos
        self.target_pos = None  # Se asignara cuando reciba el mensaje MQTT
        self.robot_size = ROBOT_SIZE
        self._stop_event = threading.Event()
        
        # Configurar el cliente MQTT para el robot
        self.mqtt_client = mqtt.Client()
        self.mqtt_client.on_message = self.on_message
        self.mqtt_client.connect(mqtt_broker, mqtt_port, 60)
        self.mqtt_client.subscribe(f"{self.name}/target_pos")
        
    # Funcion de callback que se ejecuta cuando se recibe un mensaje 
    def on_message(self, client, userdata, msg):
        # Decodificar el mensaje JSON que contiene las coordenadas del objetivo
        message = json.loads(msg.payload.decode())
        self.target_pos = message['target']
        print(f"{self.name} ha recibido el objetivo: {self.target_pos}")
        
    def run(self):
        # Iniciar el loop del cliente MQTT en un hilo separado para no bloquear
        threading.Thread(target=self.mqtt_client.loop_forever).start()
        
        # Esperar hasta que se reciba el objetivo
        while self.target_pos is None:
            time.sleep(0.1)  
        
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
            # Mientras el robot no este en el objetivo:
            self.move_towards_target()	# Moverse hacia el objetivo
            self.update_position_on_canvas()  # Actualizar posicion en el canvas
            time.sleep(0.5)  # Pausa para simular el movimiento
            
        if not self._stop_event.is_set():
            print(f"{self.name} ({self.color}) - Ha llegado a la posición {self.target_pos}!")

    def move_towards_target(self):
        # Si no esta definido el objetivo del robot, no moverse
        if self.target_pos is None:
            return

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

    def update_position_on_canvas(self):
        # Actualizar la posición del robot en el canvas
        self.canvas.coords(
            self.robot_shape,
            self.current_pos[0] * self.robot_size, self.current_pos[1] * self.robot_size,
            (self.current_pos[0] + 1) * self.robot_size, (self.current_pos[1] + 1) * self.robot_size)

    def stop(self):
        self._stop_event.set()

# Clase RobotSimulatorApp: Se encarga de gestionar la ventana principal y la simulacion
class RobotSimulatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Simulador de Robots")

        self.canvas = tk.Canvas(self.root, width=ROBOT_SIZE * WINDOW_SIZE, height=ROBOT_SIZE * WINDOW_SIZE)
        self.canvas.pack()

        self.start_button = tk.Button(self.root, text="Iniciar Simulación", command=self.start_simulation)
        self.start_button.pack(pady=10)

        # Crear los robots
        self.robots = [
            Robot(self.canvas, 1, "Robot1", "red", [1, 1]),
            Robot(self.canvas, 2, "Robot2", "green", [48, 1]),
            Robot(self.canvas, 3, "Robot3", "blue", [1, 48])
        ]
        self.display_initial_positions()
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)

    def display_initial_positions(self):
        for robot in self.robots:
            robot.robot_shape = self.canvas.create_oval(
                robot.current_pos[0] * robot.robot_size, robot.current_pos[1] * robot.robot_size,
                (robot.current_pos[0] + 1) * robot.robot_size, (robot.current_pos[1] + 1) * robot.robot_size,
                fill=robot.color)

    def start_simulation(self):
        # Publicar los objetivos de cada robot
        self.publish_robot_targets()
        
        # Arrancar los robots
        for robot in self.robots:
            robot.start()
        
        # Deshabilitar el boton de inicio de la simulacion
        self.start_button["state"] = "disabled"

    def publish_robot_targets(self):
        # Conectar publicador con el broker mqtt
        client = mqtt.Client()
        client.connect(mqtt_broker, mqtt_port, 60)
        
        # Definir objetivos de cada robot
        targets = {
            "Robot1": [15, 5],
            "Robot2": [20, 30],
            "Robot3": [40, 40]
        }
        
        # Publicar cada objetivo con el topic respectivo de cada robot
        for robot_name, target in targets.items():
            topic = f"{robot_name}/target_pos"
            publish_robot_target(client, topic, target)
            
        # Esperar 0.01s para asegurarse de que todos los mensajes son publicados antes de desconectar
        time.sleep(0.01)   # IMPORTANTE 
        
        # Desconectar publicador
        client.disconnect()

    def stop_simulation(self):
        for robot in self.robots:
            robot.stop()

    def on_closing(self):
        self.stop_simulation()
        self.root.destroy()


# ---------------------------------------------------------------
# FUNCIONES
# ---------------------------------------------------------------

# Funcion para enviar el objetivo del robot por su topic correspondiente
def publish_robot_target(client, topic, target):
    message = json.dumps({"target": target})
    client.publish(topic, message)
    print(f"Publicando objetivo {target} en {topic}")


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------

# Crear la ventana principal y ejecutar el simulador
root = tk.Tk()
app = RobotSimulatorApp(root)
root.mainloop()

### End of file ###