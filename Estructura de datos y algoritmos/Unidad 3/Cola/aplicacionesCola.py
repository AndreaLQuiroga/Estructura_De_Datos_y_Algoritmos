from colaSecuencial import Cola
import random

def Simulacion(tiempo):
    tiempo_llegada = 2
    cajero = 0  # 0 = libre, >0 = ocupado con tiempo restante
    reloj = 0
    cont = 0
    acumularTiempo = 0
    colaSecuencial = Cola()
    while reloj < tiempo:
        n = random.uniform(0.0, 1.0)
        # Llega un cliente
        if 0 <= n <= (1 / tiempo_llegada):
            colaSecuencial.Insertar(reloj)
        # Si el cajero está libre y hay clientes, atiende a uno
        if cajero == 0 and not colaSecuencial.Vacia():
            cliente = colaSecuencial.Suprimir()
            tiempoEspera = reloj - cliente
            acumularTiempo += tiempoEspera
            cont += 1
            cajero = 5  # tiempo de atención
        # Si el cajero está ocupado, descuenta tiempo
        if cajero > 0:
            cajero -= 1
        reloj += 1

    if cont > 0:
        print(f"El tiempo de espera promedio de los clientes atendidos es: {acumularTiempo / cont}")
    else:
        print("No se atendió ningún cliente.")

    suma = 0
    cant = 0
    while not colaSecuencial.Vacia():
        client = colaSecuencial.Suprimir()
        suma += reloj - client
        cant += 1
    if cant > 0:
        print(f"El tiempo de espera promedio de los clientes no atendidos es: {suma / cant}")
    else:
        print("No quedaron clientes sin atender.")
    print(f"La cantidad de clientes no atendidos es: {cant}")

if __name__ == "__main__":
    Simulacion(240)
    