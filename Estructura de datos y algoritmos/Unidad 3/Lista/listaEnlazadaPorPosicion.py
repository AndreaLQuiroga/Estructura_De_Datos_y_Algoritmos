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

class ListaEnlazadaPorPosicion:
	__cabeza = None
	__cantidad = 0

	def __init__(self):
		self.__cabeza = None
		self.__cantidad = 0

	def InsertarPorPosicion(self, pos, dato):
		nuevo = Nodo(dato)
		if pos < 0 or pos > self.__cantidad:
			print("Posición fuera de rango")
			return
		if pos == 0:
			nuevo.set_siguiente(self.__cabeza)
			self.__cabeza = nuevo
		else:
			actual = self.__cabeza
			for _ in range(pos - 1):
				actual = actual.get_siguiente()
			nuevo.set_siguiente(actual.get_siguiente())
			actual.set_siguiente(nuevo)
		self.__cantidad += 1

	def SuprimirPorPosicion(self, pos):
		if self.__cabeza is None or pos < 0 or pos >= self.__cantidad:
			print("Posición fuera de rango o lista vacía")
			return
		if pos == 0:
			self.__cabeza = self.__cabeza.get_siguiente()
		else:
			actual = self.__cabeza
			for _ in range(pos - 1):
				actual = actual.get_siguiente()
			actual.set_siguiente(actual.get_siguiente().get_siguiente())
		self.__cantidad -= 1

	def BuscarPorPosicion(self, pos):
		if self.__cabeza is None or pos < 0 or pos >= self.__cantidad:
			print("Posición fuera de rango o lista vacía")
			return
		actual = self.__cabeza
		for _ in range(pos):
			actual = actual.get_siguiente()
		print(actual.get_dato())

	def Recorrer(self):
		actual = self.__cabeza
		while actual is not None:
			print(actual.get_dato())
			actual = actual.get_siguiente()
