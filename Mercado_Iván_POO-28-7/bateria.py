class Bateria:
    __marca = "CATL"
    __patent: str
    __cap_carga: int
    __carga: int

    def __init__(self, patente, capacidad, carga):
        self.__patent = patente
        self.__cap_carga = capacidad
        self.__carga = carga

    def get_cap_carga(self):
        return self.__cap_carga

    def get_carga(self):
        return self.__carga

    @classmethod
    def get_marca(cls):
        return cls.__marca
    
    def energia_disp(self):
        energ = (self.get_cap_carga() - self.get_carga())/10
        return energ

    