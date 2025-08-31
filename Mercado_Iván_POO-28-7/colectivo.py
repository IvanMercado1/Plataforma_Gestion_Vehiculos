from vehiculo import Vehiculo

class Colectivo(Vehiculo):
    __nom_emp: str
    __tipo_comb: str
    __cap_comb: int

    def __init__(self, patente, capacidad, km, nom_emp, tipo_comb, cap_comb):
        super().__init__(patente, capacidad, km)
        self.__nom_emp = nom_emp
        self.__tipo_comb = tipo_comb
        self.__cap_comb = cap_comb


    def get_nom_emp(self):
        return self.__nom_emp
    
    def get_tipoC(self):
        return self.__tipo_comb
    
    def get_capC(self):
        return self.__cap_comb
    
    def condicion(self):
        if self.__tipo_comb == "gasoil":
            consumo = 0.2
        elif self.__tipo_comb == "gnc":
            consumo = 0.15
        return consumo 

    def get_tipo(self):
        return "Colectivo"

