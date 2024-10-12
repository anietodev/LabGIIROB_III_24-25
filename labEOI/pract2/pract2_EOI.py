import matplotlib.pyplot as plt
import time
import threading 

MAX_VALOR = 20
MIN_VALOR = 0

#Codigo del hilo visualizador 
visualizar = False 
valores = [] 
def visualizador(contenedor): 
    while visualizar: 
        valores.append(contenedor.leer_valor()) 
        time.sleep(0.1) #para actualizar valor diez veces x seg. 

class Grafica (): 
    def __init__(self,v): 
        self.datos_grafica = v 
        #Configuramos la gráfica 
        self.fig = plt.figure() 
        self.ax = self.fig.add_subplot(111) 
        self.hl, = plt.plot(self.datos_grafica) 
        plt.ylim(MIN_VALOR-1, MAX_VALOR+1) 
        plt.xlim(0, len(v)) 
        plt.show()

class Contenedor: 
    def __init__(self): 
        self.monitor = threading.Condition() 
        self.var_compartida = MIN_VALOR 
        
    def incrementar(self):
         with self.monitor: 
            while self.var_compartida >= MAX_VALOR: 
                self.monitor.wait() 
            self.var_compartida += 1
            self.monitor.notify_all() 
     
    def decrementar(self): 
        with self.monitor: 
            while self.var_compartida <= MIN_VALOR: 
                self.monitor.wait()  
            self.var_compartida -= 1 
            self.monitor.notify_all() 

    def leer_valor(self): 
        with self.monitor: 
            resource = self.var_compartida
            #self.monitor.notify_all() 
            return resource 


def incrementar_thread(contenedor):
    for i in range(20):
        contenedor.incrementar() 
        print(f"Incrementada {contenedor.var_compartida}")
        time.sleep(0.1)
        
def decrementar_thread(contenedor): 
    for i in range(20):
        contenedor.decrementar()
        print(f"Decrementada {contenedor.var_compartida}")
        time.sleep(0.1)
 
if __name__ == '__main__': 
    contenedor = Contenedor() 
    visualizar = True 
 
    hilo_productor = threading.Thread(target=incrementar_thread, 
args=(contenedor,)) 
    hilo_consumidor = threading.Thread(target=decrementar_thread, 
args=(contenedor,)) 
    hilo_visualizador = threading.Thread(name='Visualizador',
target=visualizador,args=(contenedor,)) 

    hilo_visualizador.start()

    hilo_productor.start() 
    hilo_consumidor.start()

    hilo_productor.join() 
    hilo_consumidor.join()

    visualizar = False 
    hilo_visualizador.join() 
    mi_grafica = Grafica(valores) 
