class usuario:
    def __init__(self, contraseña: str, correo: str) -> None:
        self.__contraseña = contraseña
        self.__correo = correo

    @property
    def contraseña(self) -> str:
        return self.__contraseña
    @property
    def correo(self) -> str:
        return self.__correo

    @correo.setter
    def correo(self, nuevo_correo: str) -> None:
        self.__correo = nuevo_correo

    @contraseña.setter
    def contraseña(self, nueva_contraseña: str) -> None:
        self.__contraseña = nueva_contraseña

    def __str__(self):
        return f"Usuario: {self.correo}"
    
    
     