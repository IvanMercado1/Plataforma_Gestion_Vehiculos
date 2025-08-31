import csv
from nodo import Nodo
from colectivo import Colectivo
from electrico import Electrico


class ListaVehiculos:
    __comienzo: Nodo
    __actual: Nodo
    __tope: int
    __indice: int 

    def __init__(self):
        self.__comienzo = None
        self.__actual = None
        self.__tope = 0
        self.__indice = 0

    def __iter__(self):
        self.__actual = self.__comienzo
        self.__indice = 0
        return self
    
    def __next__(self):
        if self.__actual is None or self.__indice >= self.__tope:
            raise StopIteration
        else:
            dato = self.__actual.get_vehiculo()
            self.__actual = self.__actual.get_siguiente()
            self.__indice += 1
            return dato

    def agregar_vehiculo(self, nodo):
        if self.__comienzo == None:
            self.__comienzo = nodo
            self.__tope += 1
        else:
            aux = self.__comienzo
            self.__comienzo = nodo
            self.__comienzo.set_siguiente(aux)
            self.__tope += 1

    
    def cargar_vehiculos(self):
        archivo = open("Vehiculos.csv", "r", encoding = "utf-8-sig")
        reader = csv.reader(archivo, delimiter=";")
        next(reader)
        for fila in reader:
            if fila[0] == "C":
                nodo = Nodo(Colectivo(fila[1], int(fila[2]), float(fila[3]), fila[4], fila[5], int(fila[6])))
                self.agregar_vehiculo(nodo)
            elif fila[0] == "E":
                unElectrico = Electrico(fila[1], int(fila[2]), float(fila[3]), int(fila[4]), float(fila[5]))
                archivo2 = open("Baterias.csv", "r", encoding="utf-8-sig")
                reader2 = csv.reader(archivo2)
                for fila2 in reader2:
                    if fila2[0] == fila[1]:
                        unElectrico.agregar_bateria(fila[0], int(fila[1]), int(fila[2]))
                archivo2.close()
                nodo = Nodo(unElectrico)
                self.agregar_vehiculo(nodo)
            else:
                print("Tipo de vehiculo desconocido: ", fila[0])
        archivo.close()

    def agregar_colectivo(self, indice, pat, cap, km, nom, tipo, capa):
        if indice < 0 or indice > self.__tope:
            raise IndexError
        else:
            nodo = Nodo(Colectivo(pat, cap, km, nom, tipo, capa))
            i = 1
            aux = self.__comienzo
            while i < indice-1:
                aux = aux.get_siguiente()
                i += 1
            nodo = aux.get_siguiente()
            aux.set_siguiente(nodo)
    
            




    