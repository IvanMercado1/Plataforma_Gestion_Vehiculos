from listaVehiculos import ListaVehiculos
from electrico import Electrico
from colectivo import Colectivo

def menu(op, lV):
    if op == 1:
        distancia = float(input("Ingrese distancia en km: "))
        for v in lV:
            if isinstance(v, Electrico):
                if  v.energia_total() > distancia:
                    print(v.get_patente)
    elif op == 2:
        for v in lV:
            if isinstance(v, Electrico):
                print(v)
                print("Tipo de vehiculo: Electrico")
            else:
                print(v)
                print("Tipo de vehiculo: Colectivo")
    elif op == 3:
        pat = input("Ingrese la patente del colectivo: ")
        cap = int(input("Ingrese la capacidad: "))
        km = float(input("Ingrese km: "))
        nom = input("Ingrese nombre de empresa: ")
        tipo = input("Ingrese el tipo de combustible: ")
        capa = int(input("ingrese la capacidad del colectivo: "))
        indice = int(input("Ingrese el indice en donde agregar el colectivo: "))
        try:
            lV.agregar_colectivo(indice, pat, cap, km, nom, tipo, capa)
        except IndexError:
            print("El indice ingresado no está dentro de rango")

    elif op == 4:
        print("Usted ha salido del programa.")
    else:
        print("Opción invalida. Por favor intente de nuevo.")


if __name__ == "__main__":
    lV = ListaVehiculos()
    lV.cargar_vehiculos()
    op = 0
    while op != 4:
        print("1. Listar patentes de electricos que pueden recorrer cierta cantidad de km")
        print("2. Mostrar datos vehiculos")
        print("3. Agregar un colectivo a un lugar de la lista")
        print("4. Salir")
        op = int(input("Ingrese una opcion: "))
        menu(op, lV)