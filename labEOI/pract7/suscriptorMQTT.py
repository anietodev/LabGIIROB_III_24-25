# Importar la biblioteca de sockets 
import paho.mqtt.client as mqtt
import threading
import socket
import json

# Configurar el cliente MQTT
mqtt_broker = "localhost"
mqtt_port = 1883

# Crear un socket UDP 
udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) 
   
# Funcion de callback que se ejecuta cuando se recibe un mensaje 
def on_message(client, userdata, msg):
    # Decodificar el mensaje JSON 
    message = json.loads(msg.payload.decode())
    sensor = message['Sensor']
    print(f"{sensor} ha recibido el objetivo: {message['Value']}")
    
    if (sensor == 1):
        # Obtener la dirección IP y el puerto del servidor 
        server_address = ('localhost', 3000)
    elif sensor == 2:
        server_address = ('localhost', 3001) 
    elif sensor == 3:
        server_address = ('localhost', 3002)
        
    the_msg_str = json.dumps(message)
    udp_socket.sendto(the_msg_str.encode(), server_address)
  

def suscriptorSensor():
    # Configurar el cliente MQTT para el robot      
    mqtt_client = mqtt.Client()
    mqtt_client.on_message = on_message
    mqtt_client.connect(mqtt_broker, mqtt_port, 60)
    mqtt_client.subscribe(f"{threading.current_thread().name}/data")
    
    # Mantener la conexión para recibir mensajes
    mqtt_client.loop_forever()
    

if __name__ == '__main__': 
    # Crear threads
    thread1 = threading.Thread(target=suscriptorSensor, name="Sensor1")
    thread2 = threading.Thread(target=suscriptorSensor, name="Sensor2")
    thread3 = threading.Thread(target=suscriptorSensor, name="Sensor3")
    # Iniciar threads
    thread1.start()
    thread2.start()
    thread3.start()
    # Esperar que los threads terminen
    thread1.join()
    thread2.join()
    thread3.join()

    
