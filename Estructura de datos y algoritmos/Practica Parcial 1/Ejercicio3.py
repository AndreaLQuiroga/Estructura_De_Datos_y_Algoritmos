class Nodo:
	__dato = None
	__siguiente = None

	def __init__(self, dato):
		self.__dato = dato
		self.__siguiente = None

	def get_dato(self):
		return self.__dato

	def set_dato(self, dato):
		self.__dato = dato

	def get_siguiente(self):
		return self.__siguiente

	def set_siguiente(self, siguiente):
		self.__siguiente = siguiente

class ListaEnlazadaPorContenido:
	__cabeza = None
	__cantidad = 0

	def __init__(self):
		self.__cabeza = None
		self.__cantidad = 0

	def Insertar(self, dato):
		nuevo = Nodo(dato)
		if self.__cabeza is None or dato < self.__cabeza.get_dato():
			nuevo.set_siguiente(self.__cabeza)
			self.__cabeza = nuevo
		else:
			actual = self.__cabeza
			anterior = None
			while actual is not None and dato >= actual.get_dato():
				anterior = actual
				actual = actual.get_siguiente()
			nuevo.set_siguiente(actual)
			anterior.set_siguiente(nuevo)
		self.__cantidad += 1

	def Eliminar(self, dato):
		actual = self.__cabeza
		anterior = None
		while actual is not None:
			if actual.get_dato() == dato:
				if anterior is None:
					self.__cabeza = actual.get_siguiente()
				else:
					anterior.set_siguiente(actual.get_siguiente())
				self.__cantidad -= 1
				print(f"Elemento {dato} eliminado")
				return True
			anterior = actual
			actual = actual.get_siguiente()
		print("No se encontró el elemento a eliminar")
		return False

	def Buscar(self, dato):
		actual = self.__cabeza
		pos = 1
		while actual is not None:
			if actual.get_dato() == dato:
				print(f"El dato se encuentra en la posición: {pos}")
				return True
			actual = actual.get_siguiente()
			pos += 1
		print("No se encontró el elemento")
		return False

	def Mostrar(self):
		actual = self.__cabeza
		elementos = []
		while actual is not None:
			elementos.append(str(actual.get_dato()))
			actual = actual.get_siguiente()
		print(" -> ".join(elementos) if elementos else "Lista vacía")

	def Longitud(self):
		return self.__cantidad