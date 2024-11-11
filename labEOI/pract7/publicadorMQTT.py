# Importar la biblioteca de sockets 
import paho.mqtt.client as mqtt
import threading
import time
import json
import random

# Configurar el cliente MQTT
mqtt_broker = "localhost"
mqtt_port = 1883

# Funcion para enviar el objetivo del robot por su topic correspondiente
def publish_data_sensor(client, topic, dato, sensor):
    the_time = time.strftime("%H:%M:%S")
    the_msg = {'Sensor': sensor, 'C_F': 'C', 'Value': dato.__str__(), 'Time': the_time}
    the_msg_str = json.dumps(the_msg)
    client.publish(topic, the_msg_str)
    print(f"Publicando valor {dato} en {topic}")
   

def sensor(minVal, maxVal):
    # Conectar publicador con el broker mqtt
    client = mqtt.Client()
    client.connect(mqtt_broker, mqtt_port, 60)
    topic = f"{threading.current_thread().name}/data"
    dato = minVal
    sensor = 0
    if(threading.current_thread().name == "Sensor1"):
        sensor = 1
    elif(threading.current_thread().name == "Sensor2"):
        sensor = 2
    elif(threading.current_thread().name == "Sensor3"):
        sensor = 3
        
    while True:
        dato = random.randint(minVal, maxVal)
        # Publicar 
        publish_data_sensor(client, topic, dato, sensor)
        time.sleep(0.2) # 0.2 seg

if __name__ == '__main__': 
    # Crear threads
    thread1 = threading.Thread(target=sensor, name="Sensor1", args=(-100, 100))
    thread2 = threading.Thread(target=sensor, name="Sensor2", args=(0, 50))
    thread3 = threading.Thread(target=sensor, name="Sensor3", args=(0, 5000))
    # Iniciar threads
    thread1.start()
    thread2.start()
    thread3.start()
    # Esperar que los threads terminen
    thread1.join()
    thread2.join()
    thread3.join()

    
