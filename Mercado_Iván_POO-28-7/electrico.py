from vehiculo import Vehiculo
from bateria import Bateria

class Electrico(Vehiculo):
    __autonomia: int
    __eficiencia: float
    __baterias: list

    def __init__(self, patente, capacidad, km, autonomia, eficiencia):
        super().__init__(patente, capacidad, km)
        self.__autonomia = autonomia
        self.__eficiencia = eficiencia
        self.__baterias = []

    def agregar_bateria(self, patente, capacidad, carga):
        unaBateria = Bateria(patente, capacidad, carga)
        self.__baterias.append(unaBateria)

    def condicion(self):
        return self.__eficiencia

    def energia_total(self):
        i = 0
        for bat in self.__baterias:
            i += bat.energia_disp()
        return i

    def get_tipo(self):
        return "Electrico"






