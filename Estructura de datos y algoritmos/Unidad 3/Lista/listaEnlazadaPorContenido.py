class Nodo:
	def __init__(self, dato):
		self.dato = dato
		self.siguiente = None

class ListaEnlazada:
	def __init__(self):
		self.cabeza = None
		self.cantidad = 0

	def InsertarPorContenido(self, dato):
		nuevo = Nodo(dato)
		if self.cabeza is None or self.cabeza.dato >= dato:
			nuevo.siguiente = self.cabeza
			self.cabeza = nuevo
		else:
			actual = self.cabeza
			while actual.siguiente is not None and actual.siguiente.dato < dato:
				actual = actual.siguiente
			nuevo.siguiente = actual.siguiente
			actual.siguiente = nuevo
		self.cantidad += 1

	def SuprimirPorContenido(self, dato):
		if self.cabeza is None:
			print("La lista está vacía")
			return
		if self.cabeza.dato == dato:
			self.cabeza = self.cabeza.siguiente
			self.cantidad -= 1
			return
		actual = self.cabeza
		while actual.siguiente is not None and actual.siguiente.dato != dato:
			actual = actual.siguiente
		if actual.siguiente is None:
			print("No se encontró el elemento")
		else:
			actual.siguiente = actual.siguiente.siguiente
			self.cantidad -= 1

	def BuscarPorContenido(self, dato):
		actual = self.cabeza
		pos = 1
		while actual is not None:
			if actual.dato == dato:
				print(f"El dato se encuentra en la posición: {pos}")
				return True
			actual = actual.siguiente
			pos += 1
		print("No se encontró el elemento")
		return False

	def Recorrer(self):
		actual = self.cabeza
		while actual is not None:
			print(actual.dato)
			actual = actual.siguiente
