class Nodo ():
    __Dato:int
    __Izquierdo:None
    __Derecho:None

    def __init__(self, dato):
        self.__Dato = dato
        self.__Izquierdo = None
        self.__Derecho = None

    def getDato (self):
        return self.__Dato
    
    def setDato (self, num):
        self.__Dato = num

    def getIzquierdo (self):
        return self.__Izquierdo
    
    def setIzquierdo (self, num):
        self.__Izquierdo = num
    
    def getDerecho (self):
        return self.__Derecho
    
    def setDerecho (self, num):
        self.__Derecho = num


class Arbol():
    __Raiz:Nodo
    
    def getRaiz(self):
        return self.__Raiz
    
    def setRaiz(self, num):
        self.__Raiz = num
    
    def __init__ (self):
        self.__Raiz=None
        
    def Insertar (self, cont, num):
        nuevo = Nodo(num)
        if self.__Raiz is None:
            self.setRaiz(nuevo)
        else:
            if nuevo.getDato() > cont.getDato():
                if cont.getDerecho() is None:
                    cont.setDerecho(nuevo)
                else:    
                    self.Insertar(cont.getDerecho(), num)
            if nuevo.getDato() < cont.getDato():
                if cont.getIzquierdo() is None:
                    cont.setIzquierdo(nuevo)
                else:
                    self.Insertar(cont.getIzquierdo(), num)
        
    def Grado (self, Arbol):
        grado=0
        if Arbol.getIzquierdo() is not None:
            grado += 1
        if Arbol.getDerecho() is not None:
            grado += 1
        return grado

#----------------------------------------------------------------------------------------------------------------------------------------
    def ContarDescendientesDirectos (self, arbol):
        cont=0
        if arbol != None:
            if self.Grado(arbol) == 1:
                print (f"{arbol.getDato()}")
                cont = 1
            cont += self.ContarDescendientesDirectos(arbol.getIzquierdo())
            cont += self.ContarDescendientesDirectos(arbol.getDerecho())
        return cont
#----------------------------------------------------------------------------------------------------------------------------------------

    
if __name__ == "__main__":
    a=Arbol()
    a.Insertar (a.getRaiz(), 10)
    a.Insertar (a.getRaiz(), 5)
    a.Insertar (a.getRaiz(), 15)
    a.Insertar (a.getRaiz(), 16)
    a.Insertar (a.getRaiz(), 7)
    cont = a.ContarDescendientesDirectos(a.getRaiz())
    print (f"{cont}")