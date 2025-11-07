import numpy as np

class Hash ():
    __Tabla:np.array
    __Arreglo:np.array
    __AreaPrimaria:int
    __AreaOverflow:int
    __Dimension:int
    __Claves:int
    __Colisiones:int
    
    def __init__ (self, claves=800, colisiones=4):
        self.__Dimension = ((claves//colisiones)+ 20*(claves//colisiones)//100)
        self.__Tabla=np.full((self.__Dimension, colisiones), None)  #Tabla principal 
        self.__AreaPrimaria = (claves//colisiones)
        self.__AreaOverflow = (20*(claves//colisiones)//100)
        self.__Arreglo = np.full((self.__AreaPrimaria + self.__AreaOverflow, colisiones), None)    #Arreglo para saber si las colisiones estan llenas 
        self.__Claves = claves
        self.__Colisiones = colisiones
        
        
    def hash (self, dato):
        return dato % self.__AreaPrimaria
            
        
    def Recorrer (self):
        print (f"{self.__Tabla}")
        print (f"{self.__Dimension}")
            
            
if __name__ == "__main__":
    t=Hash()
    t.Recorrer()
    aux=t.hash(25)
    print (f"{aux}")
    