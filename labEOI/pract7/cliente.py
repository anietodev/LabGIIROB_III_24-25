# Importar la biblioteca de sockets 
import socket 
import time

if __name__ == '__main__': 
    # Crear un socket UDP 
    udp_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM) 
    # Obtener la dirección IP y el puerto del servidor 
    server_address = ('localhost', 3000) 
    # Enviar un mensaje al servidor (encode convierte a bytes) 
    #message = "Hola, servidor".encode()
    dato = 0
    while True:
        dato += 1
        if dato > 100:
            dato = 0
        message = str(dato).encode() 
        udp_socket.sendto(message, server_address) 
        time.sleep(0.5) # 0.5 seg
    # Recibir una respuesta del servidor  
    #(tamaño max bufer datos: 4096) 
    #data, server = udp_socket.recvfrom(4096) 
    #print("Recibido del servidor:", data.decode()) 
    # Cerrar el socket 
    udp_socket.close()