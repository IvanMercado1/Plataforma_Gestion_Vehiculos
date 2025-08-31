import abc
from abc import ABC

class Vehiculo (ABC):
    __patente: str
    __capacidad: int
    __km_recorrer: float

    def __init__(self, patente, capacidad, km):
        self.__patente = patente
        self.__capacidad = capacidad
        self.__km_recorrer = km
    
    def get_patente(self):
        return self.__patente

    def get_capacidad(self):
        return self.__capacidad

    def get_km_recorrer(self):
        return self.__km_recorrer
    
    @abc.abstractmethod
    def condicion(self):
        pass

    def consumo_final(self):
        return self.__km_recorrer * self.condicion()
    
    @abc.abstractmethod
    def get_tipo(self):
        pass

    def __str__(self):
        return "Patente: {}, " \
        "Capacidad: {}, " \
        "Consumo: {}" \
        "Tipo: {}".format(self.__patente, self.__capacidad, self.consumo_final(), self.get_tipo())