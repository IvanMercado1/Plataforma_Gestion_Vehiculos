

class Nodo:
    __vehiculo: object
    __siguiente: object

    def __init__(self, vehiculo):
        self.__vehiculo = vehiculo
        self.__siguiente = None

    def get_vehiculo(self):
        return self.__vehiculo
    
    def get_siguiente(self):
        return self.__siguiente
    
    def set_siguiente(self, siguiente):
        self.__siguiente = siguiente

        