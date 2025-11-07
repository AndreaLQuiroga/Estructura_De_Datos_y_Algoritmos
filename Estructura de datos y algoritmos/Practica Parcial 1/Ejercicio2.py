import numpy as np
import random 

class Cola():
    __Elementos: np.array
    __PrimerElemento:int
    __UltimoElemento:int
    __Cantidad:int
    __Dimension:int
    
    def __init__ (self, dimension = 5):
        self.__Elementos = np.empty (dimension, dtype=int)
        self.__PrimerElemento = 0
        self.__UltimoElemento = 0
        self.__Cantidad = 0
        self.__Dimension = dimension 
        
    def Suprimir (self):
        if self.__Cantidad == 0:
            print ("La cola esta vacia")
        else:
            aux = self.__Elementos[self.__PrimerElemento]
            self.__PrimerElemento = (self.__PrimerElemento + 1) % self.__Dimension
            self.__Cantidad -= 1
        return aux


class Simulacion ():
    colaSecuencial = Cola()
    reloj = 0
    tiempoSimulacion = 300
    empleado = 15
    tiempoLlegada = 10
    cantidadAtendidos = 0
    cantidadNoAtendidos = 0
    tiempoEsperaCliente = 0
    tiempoEsperaTotal = 0
    
    while reloj < empleado:
        n = random.uniform(0.0, 1.0)
        if 0 <= n <= (1/tiempoLlegada):
            colaSecuencial.Insertar(reloj)
        
        if empleado == 15 and not colaSecuencial.Vacia():
            solicitante = colaSecuencial.Suprimir()
            tiempoEsperaCliente = reloj - solicitante
            tiempoEsperaTotal += tiempoEsperaCliente
            cantidadAtendidos += 1
            empleado = 0
            
        if empleado < 15:
            empleado += 1
            
        reloj += 1
    
    tiempoEsperaCliente = 0
    while not colaSecuencial.Vacia():
        solicitante = colaSecuencial.Suprimir()
        tiempoEsperaCliente = reloj - solicitante
        cantidadNoAtendidos += 1
        
    if cantidadNoAtendidos > 0:
        print(f"El tiempo de espera promedio de los clientes no atendidos es: {tiempoEsperaCliente / cantidadNoAtendidos}")
    else:
        print("No quedaron clientes sin atender.")
    
    