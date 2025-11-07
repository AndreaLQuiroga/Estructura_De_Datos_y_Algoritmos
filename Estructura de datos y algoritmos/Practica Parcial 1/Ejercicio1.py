import numpy as np

class Pila ():
    __Elementos:np.array
    __Tope:int 
    __Cantidad:int
    __Dimension:int
    
    def __init__ (self, dimension = 5):
        self.__Elementos = np.empty (dimension, dtype=int)
        self.__Tope = -1
        self.__Cantidad = 0
        self.__Dimension = dimension
        
    def Pila_llena (self):
        return self.__Cantidad == self.__Dimension
        
    def Insertar (self, num):
        if self.Pila_Llena():
            print ("La pila esta llena")
        else:
            self.__Tope += 1
            self.__Elementos[self.__Tope] = num
            self.__Cantidad += 1
            